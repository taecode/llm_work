from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

response = client.chat.completions.create(
        model='gpt-5-mini',
        messages=[
            {"role":"system","content":"you are a helpful assistant"},
            {"role":"user","content":"2022년 월드컵 우승팀은?"}
            # {"role":"user","content":"2026년 동계올림픽 쇼트트랙 1500미터 금메달은 누구야?"}
        ]
)

print(response)
print(response.choices[0].message.content)