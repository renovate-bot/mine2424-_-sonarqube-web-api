FROM python:3.11-slim

WORKDIR /app

# 依存関係ファイルをコピー
COPY requirements.txt .

# 依存関係をインストール
RUN pip install --no-cache-dir -r requirements.txt

# ソースコードをコピー
COPY src/ ./src/

# 環境変数ファイルをコピー（存在する場合）
COPY .env* ./

# 実行時の作業ディレクトリをsrcに設定
WORKDIR /app/src

# エントリーポイント
CMD ["python", "main.py"]
