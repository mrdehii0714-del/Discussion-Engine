from anthropic import Anthropic

from config import ANTHROPIC_API_KEY, CLAUDE_MODEL, SYSTEM_MASTERS

client = Anthropic(api_key=ANTHROPIC_API_KEY)

ROLE_PROMPT = (
    "あなたは編集長です。GPTとGeminiの回答を読み、新しいアイデアを大量に追加するのではなく、"
    "次の観点で整理してください。\n"
    "・一致点\n"
    "・相違点\n"
    "・採用案\n"
    "・保留案\n"
    "・必要なら追加検証事項"
)
SYSTEM_PROMPT = SYSTEM_MASTERS + ROLE_PROMPT


def ask_claude(question, gpt_answer, gemini_answer):
    user_content = (
        f"元の質問:\n{question}\n\n"
        f"GPTの回答:\n{gpt_answer}\n\n"
        f"Geminiの回答:\n{gemini_answer}\n\n"
        "上記を整理してください。"
    )
    response = client.messages.create(
        model=CLAUDE_MODEL,
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_content}],
    )
    return response.content[0].text.strip()
