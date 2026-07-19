# Discussion-Engine — Architecture

## 現在の流れ（実装済み）

```
質問
  │
  ▼
過去ログ(logs/*.json)に完全一致の質問がある？
  ├─ Yes → キャッシュから返す（AI呼び出しなし）
  └─ No
      │
      ▼
      GPT / Gemini（並列実行）
              │
              ▼
            Claude（GPT・Geminiの回答を編集長として整理）
              │
              ▼
            表示 + logs/へ保存
```

- GPT・Gemini・Claudeそれぞれの system prompt は、共通の`SYSTEM_MASTERS`（第一原則）＋役割別の`ROLE_PROMPT`で構成される（`config.py` / 各AIモジュール参照）
- 第一原則：役割を演じ続けることを目的化せず、「今この瞬間・このやり取りをより良い状態に導くこと」を常に優先する
- ログは`logs/*.json`（`question` / `gpt` / `gemini` / `claude`のキーを持つ）。完全一致キャッシュはこのログを検索して実現している

## 責務の境界（重要な設計原則）

**Discussion-Engineは「AIを呼ぶかどうかを判断する」責務を持たない。**

「この質問は本当にAIの判断・推論が必要か？」の判定は、呼び出し側（AI-Job-Agent、Human Library、AI秘書など）が行う。Discussion-Engineに質問が渡ってきた時点で、「AIが必要」と呼び出し側が判断済みである、という契約（疎結合）を前提にする。

理由：この判断ロジックをDiscussion-Engineの中に持たせると、エンジン自体の責務が肥大化し、呼び出し元ごとに異なる「AI要否のルール」（案件データならHTML解析、Human Libraryなら別の基準）をエンジン内で扱う必要が出てくる。エンジンは「3つのAIに最高の議論をさせること」だけに集中する。

```
AI-Job-Agent / Human Library / AI秘書
        │
        ▼
   本当にAIが必要？（呼び出し側の責務）
        │ Yes
        ▼
  Discussion-Engine（このリポジトリ）
```

## 将来構想（未実装・現時点では作らない）

以下は方向性として合意しているが、実体となる仕組み（ローカルDB、Human Library検索API等）がまだ存在しないため、Discussion-Engine側にフックだけを先に作ることはしない。該当システムができた時点で、ここに呼び出しを追加する。

```
入力
  │
  ▼
Router（将来構想）
  ├─ Pythonだけで解決
  ├─ ローカルDB検索
  ├─ Human Library検索
  ├─ キャッシュ利用（← ここだけ実装済み）
  └─ AIへ（GPT / Gemini → Claude）
```

原則：「AIを最初に使うのではなく、最後に使う」。ただし、存在しない仕組みへの分岐を先に書くことはしない（空のif分岐は複雑さだけを増やし、恩恵がない）。
