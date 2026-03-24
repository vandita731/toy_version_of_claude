import os
from google import genai
from dotenv import load_dotenv
import argparse
from call_function import call_function
from google.genai import types
from prompts import system_prompt
from call_function import available_functions

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for _ in range(20):
        response = client.models.generate_content(
            model='gemini-2.5-flash', contents=messages,config=types.GenerateContentConfig(tools=[available_functions],system_instruction=system_prompt, temperature=0),)

        if(args.verbose):
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: { response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: { response.usage_metadata.candidates_token_count}")

        if(response.candidates):
            for i in response.candidates:
                messages.append(i.content)

        if(response.function_calls != None):
            for i in response.function_calls:
                function_call_result = call_function(i,args.verbose)
                if(function_call_result.parts == None or function_call_result.parts[0].function_response ==None or function_call_result.parts[0].function_response.response == None):
                    raise Exception("something went wrong")

                if(args.verbose):
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                
                messages.append(function_call_result)
        else:
            print(response.text)
            return 
    print(" Max iterations reached. Model did not return a final response.")
    exit(1)


if __name__ == "__main__":
    main()