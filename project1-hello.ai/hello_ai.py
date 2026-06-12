#Basic Project to an open ai model to get response from the model and print it out
#python hello_ai.py
#.env file is used to store the API key for open ai model

import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

# Check if the API key is loaded
if not api_key:
    print("Error: OPENAI_API_KEY not found in environment variables.")
    print("Please do this step")
    print("copy .env.example to .env a new .env file")
    print("get your api key from https://platform.openai.com/account/api-keys and paste it in the .env file")
    sys.exit(1)

print("API key loaded successfully.")

# create open ai client
client = OpenAI(api_key=api_key)

#define message to send to the model
my_question = "hello explain Devops with ai in 2 sentences like i am 5 years old"

model =  os.getenv("OPENAI_MODEL", "gpt-4o-mini")

# print status message
print(f"Sending question to the model open ai model: {model}")
print(f"Your question: {my_question}")
print(f"model: {model}")


# send the message to the model and get the response
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": my_question},
    ],
    max_tokens=300,
)

# extract the response content
answer_text = response.choices[0].message.content

# print the response
print("\n\n AI Response:")
print("-------------")
print(answer_text)  
print("-------------")

# show token usage
token_usage = response.usage
print("\nToken Usage:")
if response.usage:
    print(f"Prompt tokens: {token_usage.prompt_tokens}")
    print(f"Completion tokens: {token_usage.completion_tokens}")
    print(f"Total tokens: {token_usage.total_tokens}")
else:
    print("Token usage information not available.")

print("\nDone.your  first open ai response is here. you can change the question and model in the code and run it again to get different responses ")


