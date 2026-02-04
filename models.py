import os
from openai import OpenAI
print("API KEY LOADED:", os.getenv("OPENAI_API_KEY"))

client = OpenAI()   
def run_small_model(text:str)->str:
    response=client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role":"user","content":text}
        ],
        max_tokens=150
    )
    return response.choices[0].message.content

def run_large_model(text:str)->str:
    response=client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role":"user","content":text}
        ],
        max_tokens=500
    )
    return response.choices[0].message.content
    










