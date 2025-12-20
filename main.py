import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    # Load the environment variables from the .env file
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    # API key not found error
    if api_key is None:
        raise RuntimeError("API key not found")

    # Use the API key to create new instance of Gemini client
    client = genai.Client(api_key=api_key)


    # Get response from model
    parser = argparse.ArgumentParser(description="AI Agent") # Get user input
    parser.add_argument("user_prompt", type=str, help="Type user prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()


    # Create a list that holds chat history
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    # Generate_content doesn't have access to args.user_prompt so print it here
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")


    # Iterate max 20 times
    for _ in range(20):
        try:
            final_text = generate_content(client, messages, args.verbose)
            if final_text is not None:
                print("Final response:")
                print(final_text)
                break
        except Exception as e:
            print(f"Error: {e}")
    



def generate_content(client, messages, verbose):
    # Call model
    response = client.models.generate_content(model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))
    # response = client.models.generate_content(model='gemini-2.5-flash', contents=messages)
    # response = client.models.generate_content(model='gemini-2.5-flash', contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.")
    if response.usage_metadata is None:
        raise RuntimeError("Failed API request")
    
    prompt_token_count = response.usage_metadata.prompt_token_count
    candidates_token_count = response.usage_metadata.candidates_token_count
    
    # Include verbose flag
    if verbose is True:
        # print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {prompt_token_count}")       # Number of tokens in prompt that was sento to te model
        print(f"Response tokens: {candidates_token_count}") # Number of tokens in the model's response
        # print(response.text)
    # else:
    #     print(response.text)

    parts_list =[]

    # Check if function_calls has a list
    # if not response.function_calls:
    #     print("Response:")
    #     print(response.text)    # No function calls = print text normally
    # else:
    #     for function_call in response.function_calls:   # Print each function call
    #         # print(f"Calling function: {function_call.name}({function_call.args})")
    #         result = call_function(function_call, verbose)

    #         # Check if result has .parts[0].function_response.response within
    #         if (
    #             not result.parts
    #             or not result.parts[0].function_response
    #             or not result.parts[0].function_response.response
    #         ):
    #             raise RuntimeError(f"Empty function response for {function_call.name}")
    #         else:
    #             parts_list.append(result.parts[0])

    #         # Check if verbose is True
    #         if verbose:
    #             print(f"-> {result.parts[0].function_response.response}")

    if response.candidates:
        for candidate in response.candidates:
            content = candidate.content
            messages.append(content)

    if not response.function_calls and response.text:
        return response.text
    
    for function_call in response.function_calls:
        result = call_function(function_call, verbose)
        # Check if result has .parts[0].function_response.response within
        if (
            not result.parts
            or not result.parts[0].function_response
            or not result.parts[0].function_response.response
        ):
            raise RuntimeError(f"Empty function response for {function_call.name}")
        else:
            parts_list.append(result.parts[0])
        # Check if verbose is True
        if verbose:
            print(f"-> {result.parts[0].function_response.response}")

        # parts_list.append(result.parts[0])
        # if verbose:
        #     print(f"-> {result.parts[0].function_response.response}")
    

    if parts_list:
        tool_message = types.Content(
            role="user",
            parts=parts_list,
        )
        messages.append(tool_message)
            


if __name__ == "__main__":
    main()
