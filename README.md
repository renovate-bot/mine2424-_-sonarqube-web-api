# SonarQube Web API クライアント

SonarQubeのWeb APIを使用して、プロジェクトの課題（issues）を取得するPythonスクリプトです。

## 必要な環境

- Python 3.11以上 または Docker
- SonarQubeサーバーへのアクセス権限
- SonarQubeのアクセストークン

## セットアップ

### 方法1: Dockerを使用する（推奨）

#### 1. 環境変数の設定

`.env`ファイルを作成し、以下の値を設定します：

```bash
SONARQUBE_URL=https://your-sonarqube-instance.com
SONARQUBE_TOKEN=your-access-token-here
SONARQUBE_PROJECT_KEY=your-project-key
```

**重要: DockerコンテナからホストマシンのSonarQubeにアクセスする場合**

Dockerコンテナ内から`localhost`にアクセスすると、コンテナ自身を指してしまいます。ホストマシンで動いているSonarQubeサーバーにアクセスするには、以下のように設定してください：

- **macOS/Windowsの場合**: `host.docker.internal`を使用
  ```bash
  SONARQUBE_URL=http://host.docker.internal:9000
  ```

- **Linuxの場合**: `host.docker.internal`を使用（docker-compose.ymlで設定済み）
  ```bash
  SONARQUBE_URL=http://host.docker.internal:9000
  ```

- **リモートサーバーの場合**: そのままURLを指定
  ```bash
  SONARQUBE_URL=https://your-sonarqube-instance.com
  ```

#### 2. Dockerイメージのビルドと実行

**docker-composeを使用する場合：**

```bash
# イメージをビルドして実行
docker-compose up --build

# バックグラウンドで実行する場合
docker-compose up -d --build

# ログを確認
docker-compose logs -f

# 停止
docker-compose down
```

**dockerコマンドを直接使用する場合：**

```bash
# イメージをビルド
docker build -t sonarqube-web-api .

# コンテナを実行（.envファイルを使用）
docker run --env-file .env sonarqube-web-api

# または環境変数を直接指定
docker run \
  -e SONARQUBE_URL=https://your-sonarqube-instance.com \
  -e SONARQUBE_TOKEN=your-token \
  -e SONARQUBE_PROJECT_KEY=your-project-key \
  sonarqube-web-api
```

### 方法2: ローカル環境で実行する

#### 1. 依存関係のインストール

```bash
# 仮想環境の作成（推奨）
python -m venv venv

# 仮想環境の有効化
# macOS/Linux:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

# 依存関係のインストール
pip install -r requirements.txt
```

#### 2. 環境変数の設定

`.env`ファイルを作成し、以下の値を設定します：

```
SONARQUBE_URL=https://your-sonarqube-instance.com
SONARQUBE_TOKEN=your-access-token-here
SONARQUBE_PROJECT_KEY=your-project-key
```

### アクセストークンの取得方法

1. SonarQubeにログイン
2. 右上のユーザーアイコンをクリック
3. 「My Account」→「Security」タブを選択
4. 「Generate Token」をクリックしてトークンを生成
5. 生成されたトークンをコピー（再表示できないため注意）

### プロジェクトキーの確認方法

SonarQubeのプロジェクトページで、URLパラメータまたはプロジェクト設定から確認できます。
例: `https://your-sonarqube-instance.com/dashboard?id=your-project-key`

## 使用方法

### 1. 動作確認（最初の10件を表示）

```bash
# Dockerで実行
make run

# ローカル環境で実行
make local-run
```

### 2. 全issueをエクスポート（推奨）

全てのissueを重大度別にMarkdownファイルとして保存します：

```bash
# Dockerで実行
make export-issues

# ローカル環境で実行
make local-export
```

**実行ごとに日時付きディレクトリが作成されます：**
```
output/
├── 20260108_143025/    # 実行日時: 2026年1月8日 14:30:25
│   ├── issues_BLOCKER.md
│   ├── issues_CRITICAL.md
│   ├── issues_MAJOR.md
│   ├── issues_MINOR.md
│   ├── issues_INFO.md
│   └── summary.md
└── 20260108_150312/    # 別の実行
    └── ...
```

**オプション：**
```bash
# タイムスタンプディレクトリを作成しない場合
python src/export_issues.py --no-timestamp

# 特定の重大度のみエクスポート
python src/export_issues.py --severity BLOCKER
```

### 3. AIツールで問題を解決

1. **生成されたMarkdownファイルを確認**
   ```bash
   # 最新のディレクトリを確認
   ls -lt output/
   
   # サマリーを表示
   cat output/20260108_143025/summary.md
   ```

2. **Claude Code / Cursor で読み込む**
   - `output/[タイムスタンプ]/summary.md` で全体を把握
   - 重大度の高いファイル（BLOCKER, CRITICAL）から順に読み込む

3. **AIに依頼**
   ```
   このSonarQubeのissueを全て解決してください。
   重大度の高いものから順に対応してください。
   ```

### Makefileコマンド一覧

```bash
# ヘルプを表示
make help

# Dockerイメージをビルド
make build

# Dockerコンテナを起動（フォアグラウンド、ログ表示）
make run

# Dockerコンテナを起動（バックグラウンド）
make up

# Dockerコンテナのログを表示
make logs

# Dockerコンテナを停止・削除
make down

# Dockerでissueをエクスポート
make export-issues

# ローカル環境に依存関係をインストール
make local-install

# ローカル環境でスクリプトを実行
make local-run

# ローカル環境でissueをエクスポート
make local-export

# クリーンアップ（コンテナ、イメージ、キャッシュ）
make clean
```

### Dockerを直接使用する場合

```bash
# docker-composeを使用
docker-compose up

# またはdockerコマンドを直接使用
docker run --env-file .env sonarqube-web-api
```

### ローカル環境で実行する場合

環境変数を設定した後、以下のコマンドでスクリプトを実行します：

```bash
python src/main.py
```

## プロジェクト構造

```
sonarqube-web-api/
├── src/
│   ├── main.py              # メインスクリプト（動作確認用）
│   ├── export_issues.py     # Issueエクスポートスクリプト
│   └── utils/
│       ├── __init__.py
│       ├── sonarqube_client.py    # SonarQube API クライアント
│       ├── issue_fetcher.py       # Issue取得ロジック
│       └── markdown_generator.py  # Markdown生成ロジック
├── docs/
│   ├── implementation-plan.md   # 実装計画書
│   └── markdown-format.md       # Markdownフォーマット仕様
├── output/              # 生成されるMarkdownファイル（.gitignore）
│   ├── 20260108_143025/    # 実行日時ごとにディレクトリ作成
│   │   ├── issues_BLOCKER.md
│   │   ├── issues_CRITICAL.md
│   │   ├── issues_MAJOR.md
│   │   ├── issues_MINOR.md
│   │   ├── issues_INFO.md
│   │   └── summary.md
│   └── 20260108_150312/
│       └── ...
├── Dockerfile           # Dockerイメージ定義
├── docker-compose.yml  # Docker Compose設定
├── Makefile            # 便利なコマンド集
├── requirements.txt    # Python依存関係
├── .env                # 環境変数（.gitignoreに含まれる）
└── README.md           # このファイル
```

## コードの説明

### `src/main.py` - 動作確認用

最初の10件のissueを表示して、接続確認を行います。

### `src/export_issues.py` - Issueエクスポート

全てのissueを取得し、重大度別にMarkdownファイルとして保存します：

1. `.env`ファイルから環境変数を読み込み
2. SonarQubeClientを初期化
3. 全てのissueを取得（ページネーション対応）
4. 重大度別にグループ化
5. Markdownファイルを生成
6. サマリーファイルを生成

### ユーティリティモジュール

- `utils/sonarqube_client.py`: SonarQube接続管理
- `utils/issue_fetcher.py`: Issue取得とグループ化
- `utils/markdown_generator.py`: Markdownファイル生成

## トラブルシューティング

### Connection refused エラーが発生する場合（Docker使用時）

**エラーメッセージ例:**
```
ConnectionRefusedError: [Errno 111] Connection refused
HTTPConnectionPool(host='localhost', port=9000): Max retries exceeded
```

**原因:**
Dockerコンテナ内から`localhost`にアクセスすると、コンテナ自身を指してしまい、ホストマシンで動いているSonarQubeサーバーにアクセスできません。

**解決方法:**
`.env`ファイルの`SONARQUBE_URL`を`localhost`から`host.docker.internal`に変更してください：

```bash
# 変更前（エラーになる）
SONARQUBE_URL=http://localhost:9000

# 変更後（正しい）
SONARQUBE_URL=http://host.docker.internal:9000
```

**注意:**
- `host.docker.internal`は`docker-compose.yml`で既に設定済みです
- リモートサーバーのSonarQubeを使用する場合は、そのままURLを指定してください

### 認証エラーが発生する場合

- アクセストークンが正しく設定されているか確認
- トークンに必要な権限があるか確認（プロジェクトへのアクセス権限が必要）

### 接続エラーが発生する場合（ローカル環境）

- SonarQubeのURLが正しいか確認
- ネットワーク接続を確認
- SonarQubeサーバーが起動しているか確認

## ライセンス

このプロジェクトはMITライセンスの下で公開されています。
