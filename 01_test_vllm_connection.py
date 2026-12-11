import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

base_url = os.getenv("VLLM_BASE_URL")
api_key = os.getenv("VLLM_API_KEY")
model_name = os.getenv("VLLM_MODEL")

# OpenAI client object
client = OpenAI(
    base_url=base_url,
    api_key=api_key
)

# sending request to vLLM
response = client.chat.completions.create(
    model = model_name,
    messages = [
        {
            "role": "system", # system prompt
            "content": "You are a helpful AI asistant that answers in Turkish."
        },
        {
            "role": "user", # user prompt
            "content": "What is on-prem LLM, explain shortly"
        }
    ],
    temperature=0.4,
    max_tokens=400
)

answer = response.choices[0].message.content
print(f"---------- Model Answer ---------- \n{answer}")

