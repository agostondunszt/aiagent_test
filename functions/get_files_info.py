import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        file_list: list[str] = []
        for item in os.listdir(target_dir):
            filepath = os.path.join(target_dir, item)
            is_dir = os.path.isdir(filepath)
            file_size = os.path.getsize(filepath)
            file_list.append(f"- {item}: file_size={file_size} bytes, is_dir={is_dir}")

        return '\n'.join(file_list)
    except Exception as e:
        return(f"Error: listing files: {e}")
