#!/usr/bin/env python
import sys
import warnings
import os
import asyncio
import time
from datetime import datetime
from functools import wraps

from engineering_team.crew import EngineeringTeam

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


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
                            print(f"\n❌ Max retries ({max_retries}) reached. Rate limit still active.")
                            raise
                        
                        print(f"\n⏳ Rate limit detected. Waiting {delay}s before retry {retry_count}/{max_retries}...")
                        time.sleep(delay)
                        delay = min(delay * 2, 60)  # Exponential backoff, max 60s
                    else:
                        raise
            
        return wrapper
    return decorator

# Create engineering_team root output directory if it doesn't exist
_root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# output folder lives in the project engineering_team root (next to src)
os.makedirs(os.path.join(_root_dir, 'output'), exist_ok=True)

requirements = """
A simple account management system for a trading simulation platform.
The system should allow users to create an account, deposit funds, and withdraw funds.
The system should allow users to record that they have bought or sold shares, providing a quantity.
The system should calculate the total value of the user's portfolio, and the profit or loss from the initial deposit.
The system should be able to report the holdings of the user at any point in time.
The system should be able to report the profit or loss of the user at any point in time.
The system should be able to list the transactions that the user has made over time.
The system should prevent the user from withdrawing funds that would leave them with a negative balance, or
 from buying more shares than they can afford, or selling shares that they don't have.
 The system has access to a function get_share_price(symbol) which returns the current price of a share, and includes a test implementation that returns fixed prices for AAPL, TSLA, GOOGL.
"""
module_name = "accounts.py"
class_name = "Account"


def run():
    """
    Run the research crew with rate limit handling.
    """
    inputs = {
        'requirements': requirements,
        'module_name': module_name,
        'class_name': class_name
    }

    # Before running, ensure required LLM support is available (e.g., LiteLLM for Groq)
    from crewai.llm import LITELLM_AVAILABLE
    # Detect if config references Groq models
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

    # Run the crew from the engineering_team root so outputs land in engineering_team/output
    orig_cwd = os.getcwd()
    package_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    os.chdir(root_dir)

    # Ensure output is created and importable
    output_dir = os.path.join(root_dir, 'output')
    os.makedirs(output_dir, exist_ok=True)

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

    import sys
    if output_dir not in sys.path:
        sys.path.insert(0, output_dir)

    try:
        # Wrap kickoff with rate limit retry logic
        @exponential_backoff_retry(max_retries=5, initial_delay=2)
        def execute_crew():
            print("🚀 Starting crew with rate limit handling...")
            result = EngineeringTeam().crew().kickoff(inputs=inputs)
            return result
        
        result = execute_crew()
        print("✅ Crew executed successfully!")
        return result
    finally:
        os.chdir(orig_cwd)


def start_ui():
    # Launch the web UI (Gradio)
    from engineering_team.ui import start_ui as _start_ui
    _start_ui()


if __name__ == "__main__":
    import sys
    # Default behavior: launch the web UI. Pass --cli to run the crew directly.
    if '--cli' in sys.argv:
        run()
    else:
        start_ui()
