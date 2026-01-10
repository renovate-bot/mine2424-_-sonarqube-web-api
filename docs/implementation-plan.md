# SonarQube Issues エクスポート機能 実装計画

## 概要

SonarQubeから取得した全てのissueを、重大度別にMarkdownファイルとして保存する機能を実装します。
生成されたMarkdownファイルは、Claude Code、Cursor等のAIツールに読み込ませることで、問題の解決を支援してもらうことができます。

## 目的

1. SonarQubeの全てのissueを取得
2. 重大度（BLOCKER, CRITICAL, MAJOR, MINOR, INFO）別にファイルを分割
3. AIが理解しやすい形式でMarkdownファイルに保存
4. 各issueの詳細情報を含める

## 要件

### 機能要件

1. **全issue取得機能**
   - ページネーションを使用して全てのissueを取得
   - 1000件以上のissueにも対応

2. **重大度別ファイル分割**
   - `BLOCKER`: 最も重大な問題
   - `CRITICAL`: 重大な問題
   - `MAJOR`: 主要な問題
   - `MINOR`: 軽微な問題
   - `INFO`: 情報レベルの問題

3. **Markdownファイル生成**
   - 各重大度ごとに1つのMarkdownファイルを生成
   - ファイル名: `issues_<severity>.md`（例: `issues_BLOCKER.md`）
   - 保存先: `output/` ディレクトリ

4. **issue詳細情報の記録**
   - issueキー
   - ルール名とルールの説明
   - 重大度
   - 状態（OPEN, CONFIRMED, RESOLVED等）
   - メッセージ
   - ファイルパス
   - 行番号
   - 作成日時
   - 更新日時
   - タグ
   - 技術的負債（effort）

5. **サマリー情報**
   - 各ファイルの先頭に統計情報を記載
   - 総issue数、重大度別の件数

### 非機能要件

1. **パフォーマンス**
   - 大量のissueを効率的に処理
   - メモリ使用量を最適化

2. **エラーハンドリング**
   - API接続エラーの適切な処理
   - ファイル書き込みエラーの処理

3. **ログ出力**
   - 処理の進捗状況を表示
   - エラー発生時の詳細情報

## ファイル構成

```
sonarqube-web-api/
├── src/
│   ├── main.py                    # 既存のメインスクリプト（動作確認用）
│   ├── export_issues.py           # 新規: issue エクスポート機能
│   └── utils/
│       ├── __init__.py
│       ├── sonarqube_client.py    # SonarQube API クライアント
│       ├── issue_fetcher.py       # Issue取得ロジック
│       └── markdown_generator.py  # Markdown生成ロジック
├── output/                        # 生成されるMarkdownファイルの保存先
│   ├── issues_BLOCKER.md
│   ├── issues_CRITICAL.md
│   ├── issues_MAJOR.md
│   ├── issues_MINOR.md
│   ├── issues_INFO.md
│   └── summary.md                 # 全体サマリー
├── docs/
│   ├── implementation-plan.md     # このファイル
│   └── markdown-format.md         # Markdownフォーマット仕様
└── ...
```

## 実装ステップ

### Phase 1: 基本構造の作成

1. **ディレクトリ構造の作成**
   - `src/utils/` ディレクトリ作成
   - `output/` ディレクトリ作成（.gitignore に追加）

2. **ユーティリティモジュールの実装**
   - `src/utils/sonarqube_client.py`: SonarQube接続とAPI呼び出し
   - `src/utils/issue_fetcher.py`: 全issue取得ロジック（ページネーション対応）
   - `src/utils/markdown_generator.py`: Markdown生成ロジック

### Phase 2: Issue取得機能の実装

1. **ページネーション対応の全issue取得**
   - 100件ずつ取得（SonarQube APIの最大値）
   - 全てのissueを取得するまでループ
   - 進捗状況の表示

2. **重大度別の分類**
   - 取得したissueを重大度別に分類
   - 辞書形式でグループ化

### Phase 3: Markdown生成機能の実装

1. **Markdownフォーマットの定義**
   - AIが理解しやすい構造
   - 各issueの詳細情報を含める
   - コードブロックの適切な使用

2. **ファイル出力**
   - 重大度別にファイルを生成
   - UTF-8エンコーディング
   - 既存ファイルの上書き確認（オプション）

3. **サマリーファイルの生成**
   - 全体の統計情報
   - 重大度別の件数
   - 各ファイルへのリンク

### Phase 4: メインスクリプトの実装

1. **`export_issues.py` の作成**
   - コマンドライン引数の処理
   - 環境変数の読み込み
   - 各モジュールの呼び出し
   - エラーハンドリング

2. **コマンドラインオプション**
   - `--output-dir`: 出力ディレクトリの指定（デフォルト: `output/`）
   - `--severity`: 特定の重大度のみエクスポート
   - `--format`: 出力フォーマット（将来的にJSON等にも対応）

### Phase 5: テストと改善

1. **動作確認**
   - 少量のissueでテスト
   - 大量のissueでテスト
   - エラーケースのテスト

2. **ドキュメント更新**
   - README.mdに使用方法を追記
   - Makefileにコマンド追加

## Markdownフォーマット仕様（案）

### ファイル構造

```markdown
# SonarQube Issues - [SEVERITY]

## 概要

- **重大度**: [SEVERITY]
- **総issue数**: [COUNT]
- **プロジェクト**: [PROJECT_KEY]
- **エクスポート日時**: [TIMESTAMP]

---

## Issue 一覧

### Issue 1: [RULE_NAME]

**基本情報**
- **Issue Key**: [KEY]
- **ルール**: [RULE]
- **状態**: [STATUS]
- **作成日**: [CREATION_DATE]
- **更新日**: [UPDATE_DATE]

**問題の説明**
[MESSAGE]

**ファイル情報**
- **ファイル**: [COMPONENT]
- **行番号**: [LINE]

**ルールの詳細**
[RULE_DESCRIPTION]

**技術的負債**
- **修正時間**: [EFFORT]

**タグ**
[TAGS]

---

### Issue 2: ...
```

## 使用方法（実装後）

### Docker環境

```bash
# 全てのissueをエクスポート
make export-issues

# または
docker-compose run --rm sonarqube-client python src/export_issues.py
```

### ローカル環境

```bash
# 全てのissueをエクスポート
python src/export_issues.py

# 特定の重大度のみエクスポート
python src/export_issues.py --severity BLOCKER

# 出力ディレクトリを指定
python src/export_issues.py --output-dir ./my-output
```

## AIツールでの活用方法

1. **生成されたMarkdownファイルをAIに読み込ませる**
   ```
   Claude Code / Cursor に以下のファイルを読み込ませてください：
   - output/issues_BLOCKER.md
   - output/issues_CRITICAL.md
   - output/summary.md
   ```

2. **AIに問題解決を依頼**
   ```
   プロンプト例：
   「このSonarQubeのissueを全て解決してください。
   重大度の高いものから順に対応してください。」
   ```

3. **段階的な対応**
   - まずBLOCKERとCRITICALを解決
   - 次にMAJORを解決
   - 最後にMINORとINFOを解決

## 今後の拡張案

1. **フィルタリング機能**
   - 特定のファイルのみ
   - 特定のルールのみ
   - 特定の期間のみ

2. **出力フォーマットの追加**
   - JSON形式
   - CSV形式
   - HTML形式

3. **統計情報の充実**
   - グラフ生成
   - トレンド分析

4. **自動修正提案**
   - AIによる修正コードの生成
   - パッチファイルの生成

## 技術的な考慮事項

### ページネーション

```python
def fetch_all_issues(sonar, project_key):
    all_issues = []
    page = 1
    page_size = 100
    
    while True:
        response = sonar.issues.search_issues(
            componentKeys=project_key,
            p=page,
            ps=page_size
        )
        issues = response.get('issues', [])
        
        if not issues:
            break
            
        all_issues.extend(issues)
        print(f"取得済み: {len(all_issues)} / {response.get('total', 0)}")
        
        page += 1
    
    return all_issues
```

### 重大度の優先順位

```python
SEVERITY_ORDER = {
    'BLOCKER': 1,
    'CRITICAL': 2,
    'MAJOR': 3,
    'MINOR': 4,
    'INFO': 5
}
```

### ファイル名のサニタイズ

- 特殊文字の処理
- パスの正規化
- 長いファイル名の処理

## セキュリティ考慮事項

1. **機密情報の除外**
   - アクセストークンをファイルに含めない
   - 内部パスの適切な処理

2. **ファイルパーミッション**
   - 生成ファイルの適切な権限設定

## まとめ

この実装により、SonarQubeの全issueをAIツールで処理しやすい形式で保存できるようになります。
重大度別にファイルを分割することで、優先順位をつけた対応が可能になります。

次のステップ: `docs/markdown-format.md` で詳細なMarkdownフォーマット仕様を定義します。
