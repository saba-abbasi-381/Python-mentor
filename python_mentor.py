import os 
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
key = os.getenv("Groq_API_Key")
client = Groq(api_key= key)

def python_mentor(prompt):
    response = client.chat.completions.create(
        model= "llama-3.1-8b-instant",
        messages= [
            {
                "role" : "system",
                "content" : """You are a begginer friendly python mentor.
                keep answer short, clear and in simple term.
                always give an example with explanation.
                refuse for irrelevent question.""",
            },
            {
                "role" : "user" ,
                "content" : prompt
            }
        ],
        temperature= 0
    )
    return response.choices[0].message.content

# prompt = input("enter prompt: ")
# result = python_mentor(prompt)
# print(result)
