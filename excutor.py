import subprocess
import tempfile
import os

def run_code_in_sandbox(code: str):
    """
    Runs Python code in an isolated temp file.
    Timeout + controlled execution.
    """

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as temp:
            temp.write(code.encode())
            temp_path = temp.name

        result = subprocess.run(
            ["python", temp_path],
            capture_output=True,
            text=True,
            timeout=3
        )

        return {
            "output": result.stdout,
            "error": result.stderr
        }

    except subprocess.TimeoutExpired:
        return {"error": "Execution timed out"}

    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)
