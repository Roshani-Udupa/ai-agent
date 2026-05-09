from config import MAX_CHARS
def get_file_content(working_directory, file_path):
    try:
        import os
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not valid_target_file:
            raise ValueError(f'Error: Cannot read "{target_file}" as it is outside the permitted working directory')
        
        if(not os.path.isfile(target_file)):
            raise ValueError(f'Error: File not found or is not a regular file: "{target_file}"')
        
        with open(target_file, 'r') as f:
            content = f.read(MAX_CHARS)
            if(f.read(1)):
                content += f"[...File {target_file} truncated after {MAX_CHARS} characters]\n"
        return content
    except Exception as e:
        return f"Error: {str(e)}\n"