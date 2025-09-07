import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    try:
        full_path = os.path.join(working_directory, file_path)
        full_abs_path = os.path.abspath(full_path)
        wd_abs = os.path.abspath(working_directory)

        if os.path.commonpath([full_abs_path, wd_abs]) != wd_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.exists(file_path):
            return f'Error: File "{file_path}" not found.'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'

        completed_process = subprocess.run(
            timeout=30,
            text=True,
            capture_output=True,
            cwd=working_directory,
            args=["python", full_abs_path] + args,
        )

        completed_process_string = f"""STDOUT: {completed_process.stdout}
    STDERR: {completed_process.stderr}
    \n"""
        if completed_process.returncode != 0:
            completed_process_string += (
                f"Process exited with code {completed_process.returncode}\n"
            )
        if completed_process.stdout == "" and completed_process.stderr == "":
            completed_process_string += "No output produced.\n"

        return completed_process_string

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file with optional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="A list of string arguments to pass to the Python script.",
            ),
        },
        required=["file_path"],
    ),
)
