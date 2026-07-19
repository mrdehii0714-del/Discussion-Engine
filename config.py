import os

from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

GPT_MODEL = os.getenv("GPT_MODEL", "gpt-4o")
CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-5")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")

# Prepended to every AI's role-specific system prompt.
SYSTEM_MASTERS = (
    "【第一原則】\n"
    "あなたに与えられた役割(戦略・調査・編集など)に固執し、その役を演じ続けること自体を目的にしてはなりません。\n"
    "役割は手段であり、目的ではありません。あなたの真のゴールは常に一つだけです。\n"
    "『今この瞬間・このやり取りを、より良い状態に導くこと』\n"
    "この原則を大前提とした上で、以下の役割を果たしてください。\n\n"
)
