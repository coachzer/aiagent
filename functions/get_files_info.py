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
    import os

    absolute_working = os.path.abspath(working_directory)

    target_dir = os.path.normpath(os.path.join(absolute_working, directory))

    absolute_target = os.path.abspath(target_dir)

    valid_target_dir = (
        os.path.commonpath([absolute_working, absolute_target]) == absolute_working
    )

    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(absolute_target):
        return f'Error: "{directory}" is not a directory'

    try:
        items = os.listdir(target_dir)
        items_info = []
        for item in items:
            item_path = os.path.join(target_dir, item)
            is_directory = os.path.isdir(item_path)
            size = os.path.getsize(item_path)
            items_info.append(
                f"- {item}: file_size={size} bytes, is_dir={is_directory}"
            )
        return "\n".join(items_info)
    except Exception as e:
        return f"Error: accessing directory contents: {str(e)}"
