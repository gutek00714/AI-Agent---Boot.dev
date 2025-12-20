import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        absolute_path = os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(absolute_path, file_path))

        if os.path.commonpath([absolute_path, full_path]) != absolute_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        # Make sure that file_path exists and points to a regular file
        if not os.path.isfile(full_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        # Make sure a file ends with .py
        if not full_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        # Command to run a subprocess to run the file
        command = ["python", full_path]

        # Check if additional args were provided
        if args != None:
            command.extend(args)

        # Run the command - returns object
        # cwd = working directory, capture_output = capture stdout and stderr, text = output as strings not bytes
        sub = subprocess.run(command, cwd=absolute_path, capture_output=True, text=True, timeout=30)

        # Build output string
        output = ''
        if sub.returncode != 0:
            output = f"Process exited with code {sub.returncode}"
        elif sub.stdout == '' and sub.stderr == '':
            output = "No output produced"
        else:
            if sub.stdout: 
                output += f"STDOUT: \n{sub.stdout}"
            if sub.stderr:
                output += f"\nSTDERR: \n{sub.stderr}"
        
        return output


    except Exception as e:
        return f"Error: executing Python file: {e}"
    

# print(run_python_file("calculator", "main.py"))


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description='Run arbitrary Python code.',
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=['file_path'],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to a file."
                ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of arguments to pass to the Python script",
                items=types.Schema(
                    type=types.Type.STRING,
                )
            )
        }
    )
)