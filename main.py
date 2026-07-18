import os
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

from claude import ask_claude
from gemini import ask_gemini
from gpt import ask_gpt

LOG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")


def print_section(title, content):
    print("=" * 20)
    print(title)
    print("=" * 20)
    print(content)
    print()


def safe_call(func, *args, label):
    try:
        return func(*args)
    except Exception as e:
        return f"(エラー: {label}の呼び出しに失敗しました: {e})"


def save_log(question, gpt_answer, gemini_answer, claude_summary):
    os.makedirs(LOG_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(LOG_DIR, f"{timestamp}.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"Question:\n{question}\n\n")
        f.write(f"GPT:\n{gpt_answer}\n\n")
        f.write(f"Gemini:\n{gemini_answer}\n\n")
        f.write(f"Claude:\n{claude_summary}\n")


def main():
    question = input("質問を入力してください: ")

    with ThreadPoolExecutor(max_workers=2) as executor:
        gpt_future = executor.submit(safe_call, ask_gpt, question, label="GPT")
        gemini_future = executor.submit(safe_call, ask_gemini, question, label="Gemini")
        gpt_answer = gpt_future.result()
        gemini_answer = gemini_future.result()

    claude_summary = safe_call(
        ask_claude, question, gpt_answer, gemini_answer, label="Claude"
    )

    print_section("GPT", gpt_answer)
    print_section("Gemini", gemini_answer)
    print_section("Claude", claude_summary)

    save_log(question, gpt_answer, gemini_answer, claude_summary)


if __name__ == "__main__":
    main()
