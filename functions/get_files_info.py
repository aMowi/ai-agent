import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):

    working_dir_abs = os.path.abspath(working_directory)
    # print(f"{working_dir_abs}") 
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    
    if not valid_target_dir:
        # print("A")
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    is_dir = os.path.isdir(target_dir)
    if not is_dir:
        # print("B")
        return f'Error: "{directory}" is not a directory'
    
    items = os.listdir(target_dir)
    data_str = ""

    for item in items:
        try:
            item_path = os.path.join(target_dir, item)
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            data_str += f" - {item}: file_size: {file_size} bytes, is_dir={is_dir}\n" 
        except Exception as e:
            print(f"Error: {e}")


    return data_str


