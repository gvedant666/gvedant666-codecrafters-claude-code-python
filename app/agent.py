import argparse
import json
import os
import sys

from openai import OpenAI
from .tools import Tool_schema, Tool_mapping

def run_model(client : OpenAI, model : str, messages : list):
    max_loop = 5
    for i in range(max_loop):
        chat = client.chat.completions.create(
            model = model,
            messages = [messages],
            tools = Tool_schema
        )
        if not chat.choices or len(chat.choices) == 0:
            raise RuntimeError("no choices in response")
        message_assistant = chat.choices[0].message
        messages.append(message_assistant)
        
        if chat.choices[0].message.tool_calls:
            for tool_call in chat.choices[0].message.tool_calls:
                tool_name = tool_call.function.name
                tool_args = tool_call.function.arguments
                if tool_name in Tool_mapping:
                    tool_function = Tool_mapping[tool_name]
                    tool_response = tool_function(tool_args)
                    messages.append({
                        "role": "tool",
                        "name": tool_name,
                        "tool_call_id": tool_call.id,
                        "content": tool_response,
                    })
                    
                else:
                    raise RuntimeError(f"tool {tool_name} not found in Tool_mapping")
            continue
                
        if chat.choices[0].message.content:
            return chat.choices[0].message.content
    raise RuntimeError(f"exceeded max loop of {max_loop}")

