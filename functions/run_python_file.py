import os
import subprocess


def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file_path = (
            os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs
        )

        if not valid_target_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file_path]

        process = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=30,
        )

        if args:
            command.extend(args)

        exit_code = process.returncode

        return_text = ""
        if exit_code == 0:
            if process.stdout.strip() == "" and process.stderr.strip() == "":
                return "No output produced"

        if process.stdout.strip() != "":
            return_text += f"STDOUT: {process.stdout.strip()}\n"
        if process.stderr.strip() != "":
            return_text += f"STDERR: {process.stderr.strip()}\n"

        return return_text

    except Exception as e:
        return f"Error: executing Python file: {str(e)}"
