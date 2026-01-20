import os
import zipfile
from datetime import datetime
import gradio as gr
import time
from functools import wraps
import subprocess
import sys

from engineering_team.crew import EngineeringTeam


def exponential_backoff_retry(max_retries=5, initial_delay=2):
    """Decorator for exponential backoff retry with rate limit handling"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            retry_count = 0
            delay = initial_delay
            
            while retry_count < max_retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    error_msg = str(e)
                    # Check for rate limit errors
                    if 'rate_limit' in error_msg.lower() or '429' in error_msg:
                        retry_count += 1
                        if retry_count >= max_retries:
                            raise RuntimeError(f"Rate limit exceeded after {max_retries} retries. Please try again later.")
                        
                        print(f"⏳ Rate limit detected. Retrying in {delay}s (attempt {retry_count}/{max_retries})...")
                        time.sleep(delay)
                        delay = min(delay * 2, 60)  # Exponential backoff, max 60s
                    else:
                        raise
            
        return wrapper
    return decorator


def _zip_output(output_dir: str, target_zip: str):
    with zipfile.ZipFile(target_zip, 'w', zipfile.ZIP_DEFLATED) as zf:
        for root, _, files in os.walk(output_dir):
            for f in files:
                full = os.path.join(root, f)
                # skip zips produced by previous runs
                if os.path.abspath(full) == os.path.abspath(target_zip):
                    continue
                arcname = os.path.relpath(full, output_dir)
                zf.write(full, arcname)


def run_kickoff(requirements: str, module_name: str, class_name: str):
    """Run the crew with provided inputs, zip the `output` folder and return status + zip path."""
    # Determine engineering_team root directory (one level above src)
    package_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    # Keep outputs inside the engineering_team root directory
    output_dir = os.path.join(package_root, 'output')
    os.makedirs(output_dir, exist_ok=True)

    inputs = {
        'requirements': requirements,
        'module_name': module_name,
        'class_name': class_name,
    }

    # Before running, ensure required LLM support is available (e.g., LiteLLM for Groq)
    from crewai.llm import LITELLM_AVAILABLE
    agents_cfg_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'config', 'agents.yaml')
    try:
        with open(agents_cfg_file, 'r', encoding='utf-8') as f:
            agents_text = f.read()
    except Exception:
        agents_text = ''

    if 'groq/' in agents_text and not LITELLM_AVAILABLE:
        raise RuntimeError(
            'Groq models are configured but LiteLLM (litellm) is not installed.\n'
            'Install litellm (pip install litellm) and set GROQ_API_KEY in environment or .env.\n'
            'See engineering_team/GROQ_README.md for details.'
        )

    # Change cwd to package root so relative paths in configs work as before
    orig_cwd = os.getcwd()
    os.chdir(package_root)

    # Clear previous outputs so each run starts fresh
    def _clear_output_dir(path: str):
        import shutil
        for entry in os.listdir(path):
            full = os.path.join(path, entry)
            try:
                if os.path.isfile(full) or os.path.islink(full):
                    os.remove(full)
                elif os.path.isdir(full):
                    shutil.rmtree(full)
            except Exception:
                # Ignore cleanup errors
                pass

    _clear_output_dir(output_dir)

    # Ensure generated code in output/ is importable by tests and other tasks
    import sys
    if output_dir not in sys.path:
        sys.path.insert(0, output_dir)
    
    try:
        @exponential_backoff_retry(max_retries=5, initial_delay=2)
        def execute_crew_with_retry():
            return EngineeringTeam().crew().kickoff(inputs=inputs)
        
        result = execute_crew_with_retry()
        print(f"✅ Crew completed successfully: {result}")
    except Exception as e:
        error_msg = f"❌ Crew execution failed: {str(e)}"
        print(error_msg)
        os.chdir(orig_cwd)
        return error_msg, None
    finally:
        os.chdir(orig_cwd)

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    zip_name = f'run_{timestamp}.zip'
    zip_path = os.path.join(output_dir, zip_name)

    _zip_output(output_dir, zip_path)

    status = f'✅ Done — output zipped'
    return status, zip_path


def start_ui(server_name: str = '0.0.0.0', server_port: int = 7860):
    # Try to get the default requirements from main if available
    default_requirements = ''
    try:
        from engineering_team import main as main_mod  # type: ignore
        default_requirements = getattr(main_mod, 'requirements', '')
    except Exception:
        default_requirements = ''

    # Prepare UI and ensure Gradio is allowed to serve files from the output folder
    package_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    output_dir = os.path.join(package_root, 'output')
    os.makedirs(output_dir, exist_ok=True)

    with gr.Blocks(title="Engineering Team Generator") as demo:
        gr.Markdown("## Engineering Team - Generate code from requirements")

        with gr.Row():
            # LEFT COLUMN: Input form and controls
            with gr.Column(scale=1):
                gr.Markdown("### Configuration")
                req = gr.Textbox(label='Requirements', value=default_requirements, lines=12)
                
                with gr.Row():
                    module_name = gr.Textbox(label='Module name', value='accounts.py')
                    class_name = gr.Textbox(label='Class name', value='Account')

                status = gr.Textbox(label='Status', interactive=False, value='Ready')
                download = gr.File(label='Download generated output', visible=False)
                
                create_btn = gr.Button('Create & Run', variant='primary')

            # RIGHT COLUMN: Live preview of generated app
            with gr.Column(scale=1):
                gr.Markdown("### Generated App Preview")
                preview_status = gr.Textbox(label='Preview Status', value='Generated app will appear here after running...', interactive=False)
                preview_html = gr.HTML(
                    value='<div style="text-align: center; padding: 40px; color: #888;"><p>No app generated yet. Click "Create & Run" to generate code.</p></div>'
                )

        # Store process reference for cleanup
        app_process = {'proc': None}

        def on_create(r, m, c):
            try:
                # Stop previous app if running
                if app_process['proc']:
                    try:
                        app_process['proc'].terminate()
                        app_process['proc'].wait(timeout=2)
                    except:
                        pass
                
                # Run the crew
                status_text, zip_path = run_kickoff(r, m, c)
                
                # Check if execution failed (zip_path is None)
                if zip_path is None:
                    preview_msg = f'<div style="text-align: center; padding: 20px; background-color: #ffebee; border-radius: 5px;"><p>⚠ <strong>Error:</strong></p><p style="font-size: 12px; color: #d32f2f;">{status_text}</p></div>'
                    return status_text, gr.update(value=preview_msg), gr.update(visible=False)
                
                # Check if app.py was generated
                app_py_path = os.path.join(output_dir, 'app.py')
                if os.path.exists(app_py_path):
                    # Modify the app.py to use port 7861
                    try:
                        with open(app_py_path, 'r', encoding='utf-8') as f:
                            app_content = f.read()
                        
                        # Replace demo.launch() with demo.launch(server_port=7861, server_name='127.0.0.1')
                        modified_content = app_content.replace(
                            'demo.launch()',
                            'demo.launch(server_port=7861, server_name="127.0.0.1", share=False)'
                        )
                        
                        with open(app_py_path, 'w', encoding='utf-8') as f:
                            f.write(modified_content)
                    except Exception as e:
                        print(f"Warning: Could not modify app.py port: {e}")
                    
                    # Try to launch the generated app on port 7861
                    try:
                        # Build command to run the app
                        python_exe = sys.executable
                        app_process['proc'] = subprocess.Popen(
                            [python_exe, app_py_path],
                            cwd=output_dir,
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL
                        )
                        # Wait a moment for the app to start
                        time.sleep(3)
                        
                        # Embed as iframe
                        preview_msg = '''<div style="width: 100%; height: 600px; border: 1px solid #ddd; border-radius: 5px; overflow: hidden;">
                            <iframe src="http://127.0.0.1:7861" style="width: 100%; height: 100%; border: none;"></iframe>
                        </div>'''
                    except Exception as e:
                        preview_msg = f'<div style="text-align: center; padding: 20px; background-color: #fff3e0; border-radius: 5px;"><p>⚠ Could not embed app preview: {str(e)}</p><p style="font-size: 12px; color: #666;">Run manually with: python output/app.py on port 7861</p></div>'
                else:
                    preview_msg = '<div style="text-align: center; padding: 20px; background-color: #fff3e0; border-radius: 5px;"><p>⚠ App preview not available</p></div>'
                
                return status_text, gr.update(value=preview_msg), gr.update(value=zip_path, visible=True)
            
            except Exception as e:
                error_msg = f"Error: {str(e)}"
                error_html = f'<div style="text-align: center; padding: 20px; background-color: #ffebee; border-radius: 5px;"><p style="color: #d32f2f;">Error: {str(e)}</p></div>'
                return error_msg, gr.update(value=error_html), gr.update(visible=False)

        create_btn.click(
            on_create, 
            inputs=[req, module_name, class_name], 
            outputs=[status, preview_html, download]
        )

    # Launch Gradio using the previous default behavior
    demo.launch(server_name="127.0.0.1", server_port=None, share=False,allowed_paths=[
        "C:\\Users\\manoj.kadali\\Python Projects\\CrewAI-POC\\engineering-team-mcp\\engineering_team\\output"
    ])
