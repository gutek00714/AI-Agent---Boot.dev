import os
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        absolute_path = os.path.abspath(working_directory)  # Get working_directory path
        full_path = os.path.join(absolute_path, file_path)  # Join absolute_path with directory to get full path
        target_dir = os.path.normpath(full_path) 
        # Check if target_dill falls within the absolute working_directory path.
        # os.path.commonpath() - finds the longest sub-path shared by two paths.
        # if code is valid it will return True
        valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path
        if valid_target_dir is False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Read the file and return content as string
        max_chars = 10000   # Maximum string to read
        with open(target_dir, "r") as f:
            file_content_string = f.read(max_chars)

            # Check if the file was larger than max_chars
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {max_chars} characters]'

        return file_content_string

    except Exception as e:
        return f"Error: {e}"
    

schema_get_file_content = types.FunctionDeclaration(
    name='get_file_content',
    description="Gets the contents of a file as string",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to a file.",
            ),
        },
    ),
)