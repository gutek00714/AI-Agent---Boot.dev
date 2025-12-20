import os
from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        absolute_path = os.path.abspath(working_directory)
        full_path = os.path.join(absolute_path, file_path)
        target_dir = os.path.normpath(full_path)

        validate_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path

        if not validate_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        # Make sure that all parent directories of file_path exits.
        os.makedirs(os.path.dirname(target_dir), exist_ok=True)

        # Open file in write mode - "w"
        with open(target_dir, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    except Exception as e:
        return f"Error: {e}"
    


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write and overwrite files",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to a file."),
            "content": types.Schema(
                type=types.Type.STRING,
                description="A string that is used to write or overwrite the file with",
            )
        }
    )
)