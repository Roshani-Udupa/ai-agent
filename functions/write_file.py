from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        import os

        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file = (
            os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        )

        if not valid_target_file:
            raise ValueError(
                f'Error: Cannot write to "{target_file}" as it is outside the permitted working directory'
            )

        if os.path.isdir(target_file):
            raise ValueError(
                f'Error: Cannot write to "{target_file}" as it is a directory'
            )

        target_dir = os.path.dirname(target_file)
        if not os.path.exists(target_dir):
            os.makedirs(target_dir)

        with open(target_file, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{target_file}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f"Error: {str(e)}\n"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes text content to a specified file within the working directory (overwriting if the file exists)",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Text content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)
