import os 

from google.genai import types

def get_file_content(working_directory, file_path):
    result = ""

    try:
        full_path = os.path.join(working_directory, file_path)
        abs_path = os.path.abspath(full_path)
        working_abs_path = os.path.abspath(working_directory)

        if working_abs_path != abs_path[:len(working_abs_path)]:
            raise Exception(f'Cannot read "{file_path}" as it is outside the permitted working directory')
        
        if not os.path.isfile(abs_path):
            raise Exception(f'File not found or is not a regular file: "{file_path}"')
        
        with open(abs_path, "r") as f:
            contents = f.read(10000)
        
        if len(contents) == 10000:
            contents += f'[...File "{file_path}" truncated at 10000 characters]'
        
        result += contents


    except Exception as e:
        result += f"Error: {e}"

    return result


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets contents of the specified file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to get contents from, relative to the working directory.",
            ),
        },
    ),
)