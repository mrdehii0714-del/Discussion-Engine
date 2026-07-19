# Decisions

プロジェクトの重要な意思決定だけを記録する（ADR: Architecture Decision Record）。
詳細は[architecture.md](architecture.md)を参照。ここには「なぜその判断をしたか」だけを残す。

## ADR-001
Title: MVPのスコープを最小限にする
Reason:
Web UI・データベース・Docker・認証・LangChain・MCP・Redis・ベクトルDB・エージェントフレームワークは実装しない。「まず動く議論エンジン」を最速で完成させることを優先する。

## ADR-002
Title: GPT・Geminiを並列実行し、Claudeが統合する
Reason:
2つの回答を待ってから1つに整理する、という役割分担が明確。ThreadPoolExecutorで並列化することで、直列実行より高速に結果が揃う。

## ADR-003
Title: 各AIのモデル名・APIキーは.env/config.pyで一元管理する
Reason:
コードにモデル名を直書きすると、将来モデルが変わった際に複数箇所を修正する必要が出る。実際、Gemini側でモデル名が新規ユーザー向けに提供終了となる事象が発生し、config.py一箇所の修正で対応できた。

## ADR-004
Title: 各AIのsystem promptに共通の第一原則(SYSTEM_MASTERS)を強制挿入する
Reason:
役割(戦略・調査・編集)を演じること自体が目的化すると、本来のゴール(今のやり取りをより良くすること)を見失う。共通の前提を全AIに強制することで、役割はあくまで手段だと固定する。

## ADR-005
Title: API呼び出しの例外はsafe_call()で捕捉し、処理を止めない
Reason:
GPT・Geminiのどちらかが失敗しても、成功した方の回答とエラー内容をそのままClaudeに渡して続行できるようにする。1つの失敗でシステム全体が止まることを避ける。

## ADR-006
Title: ログをtxtからjsonへ変更する
Reason:
完全一致キャッシュ機能(ADR-007)の実装に、質問文の構造化された比較が必要になったため。自由形式のtxtを正規表現で解析するのは、回答本文にたまたま"GPT:"等の文字列が含まれた場合に誤動作するリスクがあり、jsonの方が確実で単純。

## ADR-007
Title: 完全一致の質問はキャッシュから返し、AIを呼ばない
Reason:
同じ質問に毎回API課金・待ち時間が発生するのは無駄。ただし「95%類似」のような曖昧な一致判定は、実装の複雑さに見合う恩恵がまだ無いため、完全一致のみをMVPの対象とする。

## ADR-008
Title: 「AIが必要か」の判定はDiscussion-Engineの外(呼び出し側)に置く
Reason:
判定ロジックをエンジン内に持たせると、呼び出し元(AI-Job-Agent、Human Libraryなど)ごとに異なる判定基準をエンジンが抱えることになり、責務が肥大化する。エンジンは「3つのAIに議論させること」に特化させる。

## ADR-009
Title: ローカルDB検索・Human Library検索のRouterはまだ実装しない
Reason:
接続先となる実際の仕組み(ローカルDB、Human Library検索API)がまだ存在しない。存在しない機能への分岐を先に書くと、コードが複雑化するだけで恩恵がない。該当システムができた時点で追加する。
