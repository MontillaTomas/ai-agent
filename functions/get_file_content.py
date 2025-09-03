import os

MAX_CHARS = 10000


def get_file_content(working_directory, file_path):
    try:
        full_path = os.path.join(working_directory, file_path)
        full_abs_path = os.path.abspath(full_path)
        wd_abs = os.path.abspath(working_directory)

        if os.path.commonpath([full_abs_path, wd_abs]) != wd_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_abs_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(full_abs_path, "r") as f:
            file_content_string = f.read(MAX_CHARS + 1)
            if len(file_content_string) > MAX_CHARS:
                file_content_string = (
                    file_content_string[:MAX_CHARS]
                    + f'...File "{file_path}" truncated at {MAX_CHARS} characters'
                )
            return file_content_string
    except Exception as e:
        return f"Error: {str(e)}"
