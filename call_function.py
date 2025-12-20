from google.genai import types
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file
from functions.get_file_content import schema_get_file_content, get_file_content

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_run_python_file, schema_write_file, schema_get_file_content],
)


# Make a dictionary with function names
function_map ={
    "get_files_info": get_files_info,
    "run_python_file": run_python_file,
    "write_file": write_file,
    "get_file_content": get_file_content,
}

def call_function(function_call, verbose=False):
    function_name = function_call.name
    function_args = dict(function_call.args)
    function_args["working_directory"] = "./calculator" # Add working_directory into dict
    # Handle verbose
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")

    # Call the function
    # check if function name is invalid
    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    
    # If name is valid = call the function
    function_to_call = function_map[function_name]
    call_result = function_to_call(**function_args)

    # Return part describing the result of the function call
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": call_result},
            )
        ],
    )
