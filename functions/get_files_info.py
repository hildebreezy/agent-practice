import os

from functions.run_python_file import schema_run_python_file
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file

from google.genai import types

def get_files_info(working_directory, directory="."):
    result = ""

    if directory == ".":
        result += "Result for current directory:"
    else:
        result += f"Result for '{directory}' directory:"

    try:
        full_path = os.path.join(working_directory, directory)
        abs_path = os.path.abspath(full_path)
        working_abs_path = os.path.abspath(working_directory)

        if working_abs_path != abs_path[:len(working_abs_path)]:
            raise Exception(f'Cannot list "{directory}" as it is outside the permitted working directory')
        
        if not os.path.isdir(abs_path):
            raise Exception(f'"{directory}" is not a directory')
        
        contents = os.listdir(abs_path)

        
        for file in contents:
            file_path = os.path.join(abs_path,file)
            result += f"\n - {file}: file_size:{os.path.getsize(file_path)}, is_dir={os.path.isdir(file_path)}"

        return result

    except Exception as e:
        result += f"\n   Error: {e}"

    return result

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)


available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)