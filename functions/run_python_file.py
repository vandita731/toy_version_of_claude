import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        absolute_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_path, file_path))
        valid_target_dir = os.path.commonpath([absolute_path, target_file]) == absolute_path

        if(not valid_target_dir):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if(not os.path.isfile(target_file)):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if(not target_file.endswith(".py")):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]

        if(args != None):
            command.extend(args)

        completedProcess_object = subprocess.run(command, cwd=working_directory,capture_output=True,text=True , timeout=30)
        result =""
        if(completedProcess_object.returncode !=0):
            result+= f"Process exited with code {completedProcess_object.returncode}\n"
        if(completedProcess_object.stdout == None or completedProcess_object.stderr == None):
            result += f"No output produced\n"
        else:
            result+= f"STDOUT: {completedProcess_object.stdout} \nSTDERR: {completedProcess_object.stderr}"
        return result
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to Python file"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="Optional arguments"
            )
        },
        required=["file_path"]
    ),
)