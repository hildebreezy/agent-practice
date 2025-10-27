import os
from dotenv import load_dotenv
from google import genai
import sys

from functions.get_files_info import schema_get_files_info, available_functions
from functions.call_function import call_function

from google.genai import types



def main(*args):
    if len(sys.argv) <= 1:
        print("No prompt provided")
        exit(1)
    
    verbose = False
    if "--verbose" in sys.argv:
        verbose = True

    system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
    user_prompt = sys.argv[1]

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    max_loops = 20
    for i in range(max_loops):

        response = client.models.generate_content(
            model='gemini-2.0-flash-001', 
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt),
        )

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if response.function_calls and len(response.function_calls) > 0:
            for function_call_part in response.function_calls:
                print(f"Calling function: {function_call_part.name}({function_call_part.args})")
                function_call_result = call_function(function_call_part,verbose)
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("invalid function call response")
                
                if verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                
                messages.append(types.Content(role="user", parts=[types.Part(text=function_call_result.parts[0].function_response.response['result'])]))
        else:
            print(response.text)
            break

    if verbose:
        print(f"""
User prompt: {user_prompt}
Prompt tokens: {response.usage_metadata.prompt_token_count}
Response tokens: {response.usage_metadata.candidates_token_count}""")


if __name__ == "__main__":
    main()
