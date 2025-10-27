import os 
import subprocess

from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    result = ""

    try:
        full_path = os.path.join(working_directory, file_path)
        abs_path = os.path.abspath(full_path)
        working_abs_path = os.path.abspath(working_directory)

        if working_abs_path != abs_path[:len(working_abs_path)]:
            raise Exception(f'Cannot execute "{file_path}" as it is outside the permitted working directory')
        
        if not os.path.isfile(abs_path):
            raise Exception(f'File "{file_path}" not found.')
        
        if abs_path[-3:] != ".py":
            raise Exception(f'"{file_path}" is not a Python file.')



        try:        
            err, out = b'', b''

            command = ["uv","run",abs_path] + args

            proc = subprocess.run(args=command, timeout=30, cwd=working_abs_path, capture_output=True)
            
            result += f"STDOUT: {proc.stdout.decode('ascii')}"
            result += f"\nSTDERR: {proc.stderr.decode('ascii')}"

            if proc.returncode != 0:
                result+=f"\nProcess exited with code {proc.returncode}"
                
        except Exception as e:
            result += f"Error: executing Python file: {e}"

    except Exception as e:
        result += f"Error: {e}"


    return result

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the specified python script with the provided arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="An array of strings representign system arguments to pass into the executed script.",
            ),
        },
    ),
)