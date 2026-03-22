import os 
from dotenv import load_dotenv
from google import genai 
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function
import sys

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError()

    client = genai.Client(api_key=api_key)

    for _ in range(20):
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages, 
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
                )
        )

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        
        if response.usage_metadata == None: 
            raise RuntimeError("Failed API Request")
        
        if args.verbose == True:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        

        if response.function_calls:
            function_responses = []
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, args.verbose)
                if not function_call_result.parts:
                    raise Exception("Parts is empty")
                
                if not function_call_result.parts[0].function_response:
                    raise Exception("Function response is empty")
                
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("Response is empty")
                
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                
                function_responses.append(function_call_result.parts[0])
            messages.append(types.Content(role="user", parts=function_responses))

        else:
            print(f"Response: \n{response.text}")
            return 
    print("Maximum iterations reached without a final response.")
    sys.exit(1)

    
    



if __name__ == "__main__":
    main()