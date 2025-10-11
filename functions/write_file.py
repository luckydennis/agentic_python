import os
from google.genai import types

def write_file(working_directory, file_path, content):

    abs_path = os.path.abspath(working_directory)

    target_file = os.path.abspath(os.path.join(working_directory, file_path))


    if not target_file.startswith(abs_path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try: 
        dir_path = os.path.dirname(target_file)
        if not os.path.exists(dir_path):
            os.mkdir(dir_path)
    
        with open(target_file, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except:
        return "Error writing to file"

schema_write_file= types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites the file content in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
) 