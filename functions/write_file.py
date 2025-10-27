import os

from google.genai import types

def write_file(working_directory, file_path, content):
    result = ""

    try:
        full_path = os.path.join(working_directory, file_path)
        abs_path = os.path.abspath(full_path)
        working_abs_path = os.path.abspath(working_directory)

        if working_abs_path != abs_path[:len(working_abs_path)]:
            raise Exception(f'Cannot read "{file_path}" as it is outside the permitted working directory')
        
        
        with open(abs_path, "w") as f:
            written = f.write(content)
        
        
        result = f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


    except Exception as e:
        result += f"Error: {e}"

    return result


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes specified contents to the specified file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to write content to, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text content to write into the specified file.",
            ),
        },
    ),
)