import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.nzela.dev/v1",
    api_key=os.environ["NZELA_API_KEY"],
    default_headers={"X-Title": "NzelaExamplesPython"},
)

res = client.chat.completions.create(
    model="deepseek/deepseek-v4-pro",
    messages=[
        {"role": "user", "content": "Give 3 idempotency rules for Mobile Money payment webhooks."}
    ],
)
print(res.choices[0].message.content)
