from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    try:
        import os
        import subprocess

        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file = (
            os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        )

        if not valid_target_file:
            raise ValueError(
                f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
            )

        if not os.path.isfile(target_file):
            raise ValueError(
                f'Error: "{file_path}" does not exist or is not a regular file'
            )

        if not target_file.endswith(".py"):
            raise ValueError(f'Error: "{file_path}" is not a Python file')

        cmd = ["python3", target_file]
        if args:
            cmd.extend(args)

        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if result.returncode != 0:
            return f"Process exited with code {result.returncode}\n"
        elif result.stdout.strip() == "" and result.stderr.strip() == "":
            return "No output produced\n"
        else:
            return f"STDOUT:\n{result.stdout} \n STDERR:\n{result.stderr}\n"

    except Exception as e:
        return f"Error: executing Python file: {str(e)}\n"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file within the working directory and returns its output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list of arguments to pass to the Python script",
            ),
        },
        required=["file_path"],
    ),
)
