from google import genai

from config import GEMINI_API_KEY, GEMINI_MODEL, SYSTEM_MASTERS

client = genai.Client(api_key=GEMINI_API_KEY)

ROLE_PROMPT = "あなたは調査担当です。"
SYSTEM_PROMPT = SYSTEM_MASTERS + ROLE_PROMPT


def ask_gemini(question):
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=question,
        config={"system_instruction": SYSTEM_PROMPT},
    )
    return response.text.strip()
