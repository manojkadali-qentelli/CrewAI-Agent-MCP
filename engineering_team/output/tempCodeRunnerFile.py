import gradio as gr
from calculator import Calculator

calculator = Calculator()

def calculate_expression(expression):
    try:
        result = calculator.calculate(expression)
        return f"Result: {result}"
    except Exception as e:
        return f"Error: {e}"

def get_history():
    history = calculator.get_history()
    return "\n".join(f"Expression: {expression}, Result: {result}" for expression, result in history)

def clear_input():
    calculator.clear_input()
    return "Input cleared."

def reset():
    calculator.reset()
    return "Calculator state reset."

def undo():
    calculator.undo()
    return "Last operation undone."

demo = gr.Blocks()

with demo:
    gr.Header("Simple Calculator")
    expression = gr.Textbox(label="Enter a mathematical expression")
    result = gr.Textbox(label="Result")
    history = gr.Textbox(label="History")
    input_clear = gr.Button("Clear Input")
    reset_button = gr.Button("Reset")
    undo_button = gr.Button("Undo")
    calculate_button = gr.Button("Calculate")

    calculate_button.click(
        calculate_expression, 
        inputs=expression, 
        outputs=result
    )

    input_clear.click(
        clear_input, 
        inputs=None, 
        outputs=None
    )

    reset_button.click(
        reset, 
        inputs=None, 
        outputs=None
    )

    undo_button.click(
        undo, 
        inputs=None, 
        outputs=None
    )

    history_button = gr.Button("Get History")
    history_button.click(
        get_history, 
        inputs=None, 
        outputs=history
    )

demo.launch()