"""
Flask application for the Arabic lexemes project
Main entry point for the web application
"""

import sys
from pathlib import Path

from dotenv import load_dotenv

from main_app import create_app

_env_file_path = Path(__file__).parents[2] / ".env"

if _env_file_path.exists():
    load_dotenv(str(_env_file_path))

app = create_app()

if __name__ == "__main__":
    """Run the Flask application"""
    debug = "debug" in sys.argv

    if debug:
        print("Debug mode enabled")
        print("Sample: http://localhost:9001/adminer.php?server=localhost&username=root&db=arlexemes")
    # ---
    app.run(debug=debug)
