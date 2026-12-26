import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a python file, with a given argument list. The function creates a subprocess, and if there is any stdout or stderr, it returns them along with the response code of the called function.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path of the function to run, relative to the working directory. This field is required.",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "List of arguments to pass to the called function. None by default.",
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_file = os.path.commonpath([abs_path, target_file]) == abs_path
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args is not None:
            command.extend(args)

        completed_process = subprocess.run(command, cwd=abs_path, capture_output=True, text=True, timeout=30)

        output_string: str = ""
        if completed_process.returncode != 0:
            output_string += f"Process exited with code {completed_process.returncode}\n"

        if not completed_process.stdout and not completed_process.stderr:
            output_string += "No output produced\n"

        if completed_process.stdout:
            output_string += f"STDOUT: {completed_process.stdout}\n"

        if completed_process.stderr:
            output_string += f"STDERR: {completed_process.stderr}\n"

        return output_string
    except Exception as e:
        return f"Error: executing Python file: {e}"
