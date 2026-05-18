import argparse
import json
import os
import sys

from openai import OpenAI
from agent import run_model

API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", default="https://openrouter.ai/api/v1")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("-p", required=True)
    args = p.parse_args()

    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    # chat = client.chat.completions.create(
    #     model="anthropic/claude-haiku-4.5",
    #     messages=[{"role": "user", "content": args.p}],
    #     tools=[{
    #         "type": "function",
    #         "function": {
    #             "name": "Read",
    #             "description": "Read and return the contents of a file",
    #             "parameters": {
    #                 "type": "object",
    #                 "properties": {
    #                     "file_path": {
    #                     "type": "string",
    #                     "description": "The path to the file to read"
    #                     }
    #                 },
    #                 "required": ["file_path"]
    #             }
    #         }
    #     }]
    # )

    model = "anthropic/claude-haiku-4.5"
    message = [{"role": "user", "content": args.p}]
    response = run_model(client, model, message)

    
    print(response.choices[0].message.content)


    # Debugs
    # print("Logs from your program will appear here!", file=sys.stderr)
    print(" Arguments passed to the program:", args, file=sys.stderr)
    chat_dir = chat.model_dump()
    print(json.dumps(chat_dir, indent=2), file=sys.stderr)



if __name__ == "__main__":
    main()
