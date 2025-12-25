from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file relative to the working directory with optional arguments and returns its output",
    parameters=types.Schema(
        type="object",
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of arguments to pass to the Python script",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
        required=["file_path"],
    ),
)


def run_python_file(working_directory, file_path, args=None):
    import os
    import subprocess

    full_path = os.path.join(working_directory, file_path)

    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(full_path):
        return f'Error: File "{file_path}" does not exist or is not a regular file'

    if not full_path.endswith(".py"):
        return f'Error: File "{file_path}" is not a Python file'

    command = ["python", full_path]
    if args:
        command.extend(args)

    build_string = ""
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=30)
        if not result.stdout or result.stderr:
            build_string += "No output produced"
        if result.stdout:
            build_string = "STDOUT:\n" + result.stdout
        if result.stderr:
            build_string += "\nSTDERR:\n" + result.stderr
        return build_string
    except subprocess.CalledProcessError as e:
        build_string = f'STDERR:\nRunning "{file_path}" failed with error:\n{e}'
        return build_string
