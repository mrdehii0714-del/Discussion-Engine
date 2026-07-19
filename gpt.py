from openai import OpenAI

from config import GPT_MODEL, OPENAI_API_KEY, SYSTEM_MASTERS

client = OpenAI(api_key=OPENAI_API_KEY)

ROLE_PROMPT = "あなたは戦略担当です。"
SYSTEM_PROMPT = SYSTEM_MASTERS + ROLE_PROMPT


def ask_gpt(question):
    response = client.chat.completions.create(
        model=GPT_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
    )
    return response.choices[0].message.content.strip()
