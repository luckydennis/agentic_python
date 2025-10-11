import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):

    abs_path = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(working_directory, file_path))


    if not target_file.startswith(abs_path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(target_file):
        return f'Error: File "{file_path}" not found.'
    if not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:

        result = subprocess.run(
            ["python3", target_file] + args,  # or ["python", "your_script.py"]
            capture_output=True,            # Captures stdout and stderr
            text=True,                      # Returns output as string, not bytes
            timeout=30,
            cwd=abs_path
        )

        if result.stdout:
            return f"STDOUT: {result.stdout}"
        if result.stderr:
            return f"STDERR: {result.stderr}"
        if result.returncode != 0:
            return "Process exited with code X"
        if not result.stderr and not result.stdout:
            return "No output produced"
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file= types.FunctionDeclaration(
    name="run_python_file",
    description="Runs python file in the specified directory, constrained to the working directory.",
      parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)