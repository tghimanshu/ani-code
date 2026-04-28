from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
import os

from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY environment variable not set.")

client = genai.Client(api_key=api_key)


def main():
    parser = argparse.ArgumentParser(description="Ani Code Project")
    parser.add_argument(
        "user_prompt", type=str, help="The prompt to send to the LLM API"
    )
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    # result = client.models.generate_content(model="gemini-2.5-flash", contents=messages)
    result = client.models.generate_content(
        model="gemma-4-31b-it",
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt),
    )

    if not result.usage_metadata:
        raise RuntimeError(
            "No usage metadata found in the response. Likely API call failed."
        )

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {result.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {result.usage_metadata.total_token_count}")
        print("Response:")

    print(result.text)


if __name__ == "__main__":
    main()
