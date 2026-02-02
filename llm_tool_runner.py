# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "openai",
#     "python-dotenv",
# ]
# ///

import os
import json
import sys
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

# Using 'uv', dependencies are installed automatically when running with:
# uv run llm_tool_runner.py

try:
    from openai import OpenAI
except ImportError:
    print("Error: 'openai' library is not installed.")
    print("If you are using 'uv', run the script with: uv run llm_tool_runner.py")
    sys.exit(1)

api_key = os.environ.get("OPENAI_API_KEY")

if not api_key:
    print("Warning: OPENAI_API_KEY environment variable is not set.")
    # api_key = "YOUR_KEY" 

client = OpenAI(api_key=api_key)

# 1. Tool definition
def calculate_multiplication(a, b):
    """Multiplies two numbers."""
    return a * b

tools = [
    {
        "type": "function",
        "function": {
            "name": "calculate_multiplication",
            "description": "Multiplies two numbers and returns the result.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": { "type": "number", "description": "First number" },
                    "b": { "type": "number", "description": "Second number" }
                },
                "required": ["a", "b"]
            }
        }
    }
]

def run_conversation():
    user_query = "How much is 123 times 456?"
    messages = [{"role": "user", "content": user_query}]
    
    print(f"--- Conversation start (uv run) ---")
    print(f"User: {user_query}")

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=messages,
            tools=tools,
            tool_choice="auto"
        )
    except Exception as e:
        print(f"\nAPI Error: {e}")
        return

    response_message = response.choices[0].message
    tool_calls = response_message.tool_calls

    if tool_calls:
        print(f"LLM: Calling tool...")
        messages.append(response_message)

        for tool_call in tool_calls:
            function_name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)
            
            if function_name == "calculate_multiplication":
                result = calculate_multiplication(args.get("a"), args.get("b"))
                print(f"Tool '{function_name}': {args} -> {result}")

                messages.append({
                    "tool_call_id": tool_call.id,
                    "role": "tool",
                    "name": function_name,
                    "content": str(result),
                })

        final_response = client.chat.completions.create(
            model="gpt-4o",
            messages=messages
        )
        print(f"LLM: {final_response.choices[0].message.content}")
    else:
        print(f"LLM: {response_message.content}")

if __name__ == "__main__":
    run_conversation()
