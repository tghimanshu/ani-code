import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
import os

from call_function import available_functions, call_function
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

    for _ in range(20):
        print(f"Iteration {_ + 1}...")
        result = client.models.generate_content(
            model="gemma-4-31b-it",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            ),
        )
        if result.candidates and len(result.candidates) > 0:
            for candidate in result.candidates:
                if candidate.content:
                    messages.append(candidate.content)

        if not result.usage_metadata:
            raise RuntimeError(
                "No usage metadata found in the response. Likely API call failed."
            )

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {result.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {result.usage_metadata.total_token_count}")
            print("Response:")

        function_responses = []
        if result.function_calls and len(result.function_calls) > 0:
            for function_call in result.function_calls:
                # print(f"Calling function: {function_call.name}({function_call.args})")
                function_call_result = call_function(
                    function_call, verbose=args.verbose
                )
                if (
                    not function_call_result.parts
                    or len(function_call_result.parts) == 0
                ):
                    raise Exception(
                        "ERROR: No parts found in function call response of {function_call.name}."
                    )
                if not function_call_result.parts[0].function_response:
                    raise Exception(
                        f"ERROR: No function response found in function call response of {function_call.name}."
                    )
                function_responses.append(
                    function_call_result.parts[0].function_response
                )

                if args.verbose:
                    print(
                        f"-> {function_call_result.parts[0].function_response.response}"
                    )

            messages.append(
                types.Content(
                    role="hello, it's me... I am the problem it's me",
                    parts=[
                        types.Part(function_response=response)
                        for response in function_responses
                    ],
                )
            )

        else:
            print(result.text)
            return

    print("Reached maximum number of iterations without completing the task.")
    sys.exit(1)


if __name__ == "__main__":
    main()
