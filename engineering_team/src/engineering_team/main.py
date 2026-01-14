#!/usr/bin/env python
import sys
import warnings
import os
from datetime import datetime

from engineering_team.crew import EngineeringTeam

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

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
    Run the research crew.
    """
    inputs = {
        'requirements': requirements,
        'module_name': module_name,
        'class_name': class_name
    }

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
        # Create and run the crew
        result = EngineeringTeam().crew().kickoff(inputs=inputs)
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
