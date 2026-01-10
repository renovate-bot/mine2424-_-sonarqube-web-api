"""
Issue取得ロジック
"""

from typing import Dict, List
from sonarqube import SonarQubeClient


def fetch_all_issues(sonar: SonarQubeClient, project_key: str) -> List[Dict]:
    """
    全てのissueを取得（ページネーション対応）

    Args:
        sonar: SonarQubeクライアント
        project_key: プロジェクトキー

    Returns:
        List[Dict]: 全てのissueのリスト
    """
    all_issues = []
    page = 1
    page_size = 100  # SonarQube APIの最大値

    print(f"プロジェクト '{project_key}' のissueを取得中...")

    while True:
        response = sonar.issues.search_issues(
            componentKeys=project_key, p=page, ps=page_size
        )
        issues = response.get("issues", [])
        total = response.get("total", 0)

        if not issues:
            break

        all_issues.extend(issues)
        print(f"取得済み: {len(all_issues)} / {total} issues")

        # 全て取得したら終了
        if len(all_issues) >= total:
            break

        page += 1

    print(f"✓ 合計 {len(all_issues)} 件のissueを取得しました")
    return all_issues


def group_issues_by_severity(issues: List[Dict]) -> Dict[str, List[Dict]]:
    """
    issueを重大度別にグループ化

    Args:
        issues: issueのリスト

    Returns:
        Dict[str, List[Dict]]: 重大度をキーとした辞書
    """
    severity_groups = {
        "BLOCKER": [],
        "CRITICAL": [],
        "MAJOR": [],
        "MINOR": [],
        "INFO": [],
    }

    for issue in issues:
        severity = issue.get("severity", "INFO")
        if severity in severity_groups:
            severity_groups[severity].append(issue)
        else:
            # 未知の重大度はINFOに分類
            severity_groups["INFO"].append(issue)

    # 統計情報を表示
    print("\n重大度別の件数:")
    for severity in ["BLOCKER", "CRITICAL", "MAJOR", "MINOR", "INFO"]:
        count = len(severity_groups[severity])
        if count > 0:
            print(f"  {severity}: {count}件")

    return severity_groups
