import subprocess
import json

def read_tool(args):
    file_path = json.loads(args).get("file_path")
    if not file_path:
        raise RuntimeError("file_path argument is required for Read tool")
    with open(file_path, "r") as f:
        return f.read()

def write_tool(args):
    data = json.loads(args)
    file_path = data.get("file_path")
    contents = data.get("content")
    if not file_path:
        raise RuntimeError("file_path argument is required for Write tool")
    if not contents:
        raise RuntimeError("contents argument is required for Write tool")
    with open(file_path, "w") as f:
        f.write(contents)
    return f"Wrote to {file_path}"

def bash_tool(args):
    command = json.loads(args).get("command")
    if not command:
        raise RuntimeError("command argument is required for Bash tool")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"Bash command failed with error: {result.stderr}")
    return result.stdout

Tool_mapping = {
    "Read": read_tool,
    "Write": write_tool,
    "Bash": bash_tool
}

Tool_schema = [
    {
        "type": "function",
        "function": {
            "name": "Read",
            "description": "Read and return the contents of a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                    "type": "string",
                    "description": "The path to the file to read"
                    }
                },
                "required": ["file_path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "Write",
            "description": "Write contents to a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                    "type": "string",
                    "description": "The path to the file to write to"
                    },
                    "content": {
                    "type": "string",
                    "description": "The content to write to the file"
                    }
                },
                "required": ["file_path", "content"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name" : "Bash",
            "description" : "Execute a bash command and return the output",
            "parameters" : {
                "type" : "object",
                "properties" : {
                    "command" : {
                        "type" : "string",
                        "description" : "The bash command to execute"
                    }
                },
                "required" : ["command"]
            }
        }
    }
]