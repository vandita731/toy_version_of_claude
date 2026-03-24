import os 
from google.genai import types
def write_file(working_directory, file_path, content):
    try:
        absolute_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_path, file_path))
        valid_target_dir = os.path.commonpath([absolute_path, target_file]) == absolute_path

        if(not valid_target_dir):
            return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'
        
        if(os.path.isdir(target_file)):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        parent_dir = os.path.dirname(target_file)
        os.makedirs(parent_dir,exist_ok = True)

        with open(target_file,"w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: something went wrong {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="writes ccontent to a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path":types.Schema(
                type=types.Type.STRING,
                description="path to write into the file"
            ),
            "content":types.Schema(
                type=types.Type.STRING,
                description="content to write into the file"
            )
            
        },
        required=["file_path", "content"]
    )
)