import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        absolute_path = os.path.abspath(working_directory)  # Get working_directory path
        full_path = os.path.join(absolute_path, directory)  # Join absolute_path with directory to get full path
        target_dir = os.path.normpath(full_path) 

        # Check if target_dill falls within the absolute working_directory path.
        # os.path.commonpath() - finds the longest sub-path shared by two paths.
        # if code is valid it will return True
        valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path
        if valid_target_dir is False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # Check if directory argument is not a directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        #
        lines = []
        for item in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item)  # Get item_path
            file_size = os.path.getsize(item_path)      # Get file size
            is_dir = os.path.isdir(item_path)           # Is item a directory?

            lines.append(f"- {item}: file_size={file_size} bytes, is_dir={is_dir}")

        # Return lines list with new lines
        return "\n".join(lines)
    
    except Exception as e:
        return f"Error: {e}"
    


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)