import argparse
import json
import os
import sys

from openai import OpenAI
from tools import Tool_schema, Tool_mapping

def run_model(client : OpenAI, model : str, message : dict):
    max_loop = 5
    for i in range(max_loop):
        chat = client.chat.completions.create(
            model = model,
            messages = [message],
            tools = Tool_schema
        )
        if not chat.choices or len(chat.choices) == 0:
            raise RuntimeError("no choices in response")
        
        if chat.choices[0].message.tool_calls:
            for tool_call in chat.choices[0].message.tool_calls:
                tool_name = tool_call.function.name
                tool_args = tool_call.function.arguments
                if tool_name in Tool_mapping:
                    tool_function = Tool_mapping[tool_name]
                    tool_response = tool_function(tool_args)
                    message = {
                        "role": "tool",
                        "content": tool_response,
                        "name": tool_name
                    }
                else:
                    raise RuntimeError(f"tool {tool_name} not found in Tool_mapping")
                
        if chat.choices[0].message.content:
            return chat.choices[0].message.content
    raise RuntimeError(f"exceeded max loop of {max_loop}")

