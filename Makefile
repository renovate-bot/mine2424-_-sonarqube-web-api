.PHONY: help build up down logs run local-install local-run export-issues local-export clean

# デフォルトターゲット
help:
	@echo "利用可能なコマンド:"
	@echo "  make build         - Dockerイメージをビルド"
	@echo "  make up            - Dockerコンテナを起動（バックグラウンド）"
	@echo "  make run           - Dockerコンテナを起動（フォアグラウンド）"
	@echo "  make down          - Dockerコンテナを停止・削除"
	@echo "  make logs          - Dockerコンテナのログを表示"
	@echo "  make export-issues - Dockerでissueをエクスポート"
	@echo "  make local-install - ローカル環境に依存関係をインストール"
	@echo "  make local-run     - ローカル環境でスクリプトを実行"
	@echo "  make local-export  - ローカル環境でissueをエクスポート"
	@echo "  make clean         - クリーンアップ（コンテナ、イメージ、キャッシュ）"

# Dockerイメージをビルド
build:
	docker-compose build

# Dockerコンテナを起動（バックグラウンド）
up:
	docker-compose up -d

# Dockerコンテナを起動（フォアグラウンド、ログ表示）
run:
	docker-compose up

# Dockerコンテナを停止・削除
down:
	docker-compose down

# Dockerコンテナのログを表示
logs:
	docker-compose logs -f

# Dockerでissueをエクスポート
export-issues:
	docker-compose run --rm sonarqube-client python export_issues.py

# ローカル環境に依存関係をインストール
local-install:
	pip install -r requirements.txt

# ローカル環境でスクリプトを実行
local-run:
	python src/main.py

# ローカル環境でissueをエクスポート
local-export:
	python src/export_issues.py

# クリーンアップ（コンテナ、イメージ、キャッシュ）
clean:
	docker-compose down -v --rmi all
	docker system prune -f
