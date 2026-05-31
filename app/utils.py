import json
import os
import subprocess



def get_tools() -> list:
    script_path = os.path.dirname(os.path.abspath(__file__))
    tools_path = os.path.join(script_path, "tools.json")

    with open(tools_path) as tools_file:
        return json.load(tools_file)
    
def get_tool_call_function(tool_call: str) -> function:
    match tool_call:
        case "Read":
            return read_file
        case "Write":
            return write_file
        case "Bash":
            return bash


def read_file(file_path: str) -> str:
    with open(file_path) as file:
        return file.read()


def write_file(file_path: str, content: str) -> str:
    with open(file_path, "w") as file:
        file.write(content)

    return f"Successfully wrote to {file_path}"

def bash(command: str) -> str:
    """Execute a shell command
    :param command: The command to execute
    """
    result = subprocess.run(command.split(), capture_output=True, text=True)
    if result.stderr:
        return result.stderr
    return result.stdout