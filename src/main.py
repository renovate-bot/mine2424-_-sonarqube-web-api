import os
from dotenv import load_dotenv
from sonarqube import SonarQubeClient

# 環境変数を読み込む
load_dotenv()

url = os.getenv("SONARQUBE_URL", "SonarQubeのURL")
token = os.getenv("SONARQUBE_TOKEN", "アクセストークン")
project_key = os.getenv(
    "SONARQUBE_PROJECT_KEY", "プロジェクト（コンポーネント）のキー名"
)

sonar = SonarQubeClient(sonarqube_url=url, token=token)

# 最初の10件のissueを取得（ps=10: ページサイズ、p=1: 1ページ目）
response = sonar.issues.search_issues(componentKeys=project_key, ps=10, p=1)

# レスポンスからissueのリストを取得
issues = response.get("issues", [])
total = response.get("total", 0)

print(f"総issue数: {total}")
print(f"取得したissue数: {len(issues)}")
print("\n=== Issue一覧 ===\n")

# 各issueの詳細を表示
for i, issue in enumerate(issues, 1):
    print(f"--- Issue {i} ---")
    print(f"キー: {issue.get('key', 'N/A')}")
    print(f"ルール: {issue.get('rule', 'N/A')}")
    print(f"重大度: {issue.get('severity', 'N/A')}")
    print(f"状態: {issue.get('status', 'N/A')}")
    print(f"メッセージ: {issue.get('message', 'N/A')}")
    print(f"ファイル: {issue.get('component', 'N/A')}")
    if "line" in issue:
        print(f"行番号: {issue.get('line', 'N/A')}")
    print()
