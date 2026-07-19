# Roadmap

- **MVP（現在）** — GPT・Gemini並列実行 → Claude統合 → 表示・ログ保存。役割プロンプト(SYSTEM_MASTERS)、例外処理、完全一致キャッシュまで実装済み
- **次** — AI-Job-Agent・Human Libraryなど呼び出し側で「本当にAIが必要か」を判定してからDiscussion-Engineへ渡す、という連携を実際に構築する
- **将来** — 類似質問キャッシュ（完全一致ではなく内容の近さで判定）、ローカルDB検索・Human Library検索を組み込んだRouter、AI秘書の中核エンジンとしての統合
