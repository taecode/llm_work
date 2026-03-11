from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

def get_ai_response(messages):
    response = client.chat.completions.create(
        model='gpt-5-mini',
        messages=messages
    )
    return response.choices[0].message.content

messages = [
    {"role":"system","content":"you are a helpful assistant"},
]

while True:
    user_input = input('사용자: ')

    if user_input == 'exit':
        break

    messages.append({"role":"user","content": user_input})
    ai_response = get_ai_response(messages)
    messages.append({"role":"assistant","content": ai_response})

    print("AI: " + ai_response)