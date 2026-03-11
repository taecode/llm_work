from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

response = client.chat.completions.create(
        model='gpt-5-mini',
        messages=[
            {"role": "system","content":"영어로 번역해줘."},
            {"role": "user","content":"바다"},
            {"role": "assistant","content": "sea"},
            {"role": "user", "content": "영어로 번역해줘."}
        ]
)

# print(response)
print(response.choices[0].message.content)