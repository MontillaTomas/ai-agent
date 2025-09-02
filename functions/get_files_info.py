import os


def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.join(working_directory, directory)
        full_abs_path = os.path.abspath(full_path)
        wd_abs = os.path.abspath(working_directory)

        if os.path.commonpath([full_abs_path, wd_abs]) != wd_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(full_abs_path):
            return f'Error: "{directory}" is not a directory'

        return _get_str_dir_content(full_abs_path)
    except Exception as e:
        return f"Error: {str(e)}"


def _get_str_dir_content(directory):
    content = ""
    for file in os.listdir(directory):
        path = os.path.join(directory, file)
        size = os.path.getsize(path)
        is_dir = os.path.isdir(path)
        content += f"- {file}: file_size={size} bytes, is_dir={is_dir}\n"
    return content
