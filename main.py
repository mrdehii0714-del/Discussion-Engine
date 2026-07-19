import json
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


def find_cached_answer(question):
    if not os.path.isdir(LOG_DIR):
        return None

    for filename in sorted(os.listdir(LOG_DIR), reverse=True):
        if not filename.endswith(".json"):
            continue
        path = os.path.join(LOG_DIR, filename)
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (json.JSONDecodeError, OSError):
            continue
        if data.get("question", "").strip() == question.strip():
            return data

    return None


def save_log(question, gpt_answer, gemini_answer, claude_summary):
    os.makedirs(LOG_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(LOG_DIR, f"{timestamp}.json")
    data = {
        "question": question,
        "gpt": gpt_answer,
        "gemini": gemini_answer,
        "claude": claude_summary,
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def main():
    question = input("質問を入力してください: ")

    cached = find_cached_answer(question)
    if cached:
        print("(過去に全く同じ質問への回答があるため、キャッシュから返します)")
        print_section("GPT", cached["gpt"])
        print_section("Gemini", cached["gemini"])
        print_section("Claude", cached["claude"])
        return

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
