"""
Markdown生成ロジック
"""

import os
from datetime import datetime
from typing import Dict, List


def escape_markdown(text: str) -> str:
    """
    Markdownの特殊文字をエスケープ

    Args:
        text: エスケープする文字列

    Returns:
        str: エスケープされた文字列
    """
    if not text:
        return ""
    # テーブル内のパイプをエスケープ
    text = str(text).replace("|", "\\|")
    return text


def format_date(date_str: str) -> str:
    """
    日付文字列をフォーマット

    Args:
        date_str: ISO形式の日付文字列

    Returns:
        str: フォーマットされた日付文字列
    """
    if not date_str:
        return "N/A"
    try:
        dt = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        return date_str


def get_severity_description(severity: str) -> str:
    """
    重大度の説明を取得

    Args:
        severity: 重大度

    Returns:
        str: 説明文
    """
    descriptions = {
        "BLOCKER": "本番環境に影響を与える可能性がある重大な問題。最優先で対応が必要",
        "CRITICAL": "セキュリティ上の問題や重大なバグ。早急な対応が必要",
        "MAJOR": "主要な問題。計画的に対応すべき",
        "MINOR": "軽微な問題。時間があるときに対応",
        "INFO": "情報レベル。改善提案やベストプラクティスの提示",
    }
    return descriptions.get(severity, "")


def get_severity_emoji(severity: str) -> str:
    """
    重大度の絵文字を取得

    Args:
        severity: 重大度

    Returns:
        str: 絵文字
    """
    emojis = {
        "BLOCKER": "🔴",
        "CRITICAL": "🟠",
        "MAJOR": "🟡",
        "MINOR": "🔵",
        "INFO": "⚪",
    }
    return emojis.get(severity, "")


def generate_issue_markdown(
    issue: Dict, issue_number: int, sonarqube_url: str, project_key: str
) -> str:
    """
    1つのissueのMarkdownを生成

    Args:
        issue: issue情報
        issue_number: issue番号
        sonarqube_url: SonarQubeのURL
        project_key: プロジェクトキー

    Returns:
        str: Markdown形式の文字列
    """
    key = issue.get("key", "N/A")
    rule = issue.get("rule", "N/A")
    severity = issue.get("severity", "N/A")
    status = issue.get("status", "N/A")
    issue_type = issue.get("type", "N/A")
    message = escape_markdown(issue.get("message", "N/A"))
    component = escape_markdown(issue.get("component", "N/A"))
    line = issue.get("line", "N/A")
    creation_date = format_date(issue.get("creationDate", ""))
    update_date = format_date(issue.get("updateDate", ""))
    effort = issue.get("effort", "N/A")
    debt = issue.get("debt", "N/A")
    tags = ", ".join(issue.get("tags", [])) or "なし"

    # テキスト範囲
    text_range = issue.get("textRange", {})
    start_line = text_range.get("startLine", line)
    end_line = text_range.get("endLine", line)
    line_info = (
        f"`{line}行目`"
        if start_line == end_line
        else f"`{start_line}行目から{end_line}行目`"
    )

    # issue詳細へのリンク
    issue_link = f"{sonarqube_url}/project/issues?id={project_key}&open={key}"
    rule_link = f"{sonarqube_url}/coding_rules?open={rule}"

    markdown = f"""
## Issue {issue_number}: {escape_markdown(rule)}

### 📋 基本情報

| 項目 | 内容 |
|------|------|
| **Issue Key** | `{key}` |
| **ルール** | `{rule}` |
| **重大度** | `{severity}` |
| **状態** | `{status}` |
| **タイプ** | `{issue_type}` |
| **作成日** | {creation_date} |
| **更新日** | {update_date} |

### 🔍 問題の説明

{message}

### 📁 ファイル情報

- **ファイルパス**: `{component}`
- **行番号**: {line_info}

### ⏱️ 技術的負債

- **修正時間（見積もり）**: {effort}
- **負債**: {debt}

### 🏷️ タグ

{tags}

### 🔗 関連リンク

- [SonarQubeでこのissueを見る]({issue_link})
- [ルールの詳細を見る]({rule_link})

---
"""
    return markdown


def generate_markdown_file(
    severity: str,
    issues: List[Dict],
    output_dir: str,
    sonarqube_url: str,
    project_key: str,
) -> str:
    """
    重大度別のMarkdownファイルを生成

    Args:
        severity: 重大度
        issues: issueのリスト
        output_dir: 出力ディレクトリ
        sonarqube_url: SonarQubeのURL
        project_key: プロジェクトキー

    Returns:
        str: 生成されたファイルパス
    """
    if not issues:
        return None

    filename = f"issues_{severity}.md"
    filepath = os.path.join(output_dir, filename)

    emoji = get_severity_emoji(severity)
    description = get_severity_description(severity)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # ヘッダーセクション
    content = f"""# {emoji} SonarQube Issues - {severity}

> このファイルには、SonarQubeから取得した{severity}レベルのissueが含まれています。
> AIツールでこのファイルを読み込み、問題の解決を支援してもらうことができます。

## 📊 概要

| 項目 | 内容 |
|------|------|
| **重大度** | {severity} |
| **総issue数** | {len(issues)}件 |
| **プロジェクト** | {project_key} |
| **エクスポート日時** | {timestamp} |
| **SonarQube URL** | {sonarqube_url} |

## 🎯 優先度

{description}

---

## 📝 Issue一覧

"""

    # 各issueの詳細
    for i, issue in enumerate(issues, 1):
        content += generate_issue_markdown(issue, i, sonarqube_url, project_key)

    # フッターセクション
    content += f"""
---

## 📝 補足情報

### このファイルの使い方

1. **AIツールに読み込ませる**
   - Claude Code、Cursor等のAIツールでこのファイルを開く
   - AIに「このSonarQubeのissueを解決してください」と依頼

2. **優先順位をつける**
   - 同じ重大度内でも、ファイルやルールごとにグループ化されている
   - 影響範囲が大きいものから対応

3. **段階的に対応**
   - 一度に全てを修正しようとせず、少しずつ対応
   - 修正後は必ずテストを実行

### 注意事項

- このファイルは自動生成されています
- 最新の情報はSonarQubeで確認してください
- 修正後は再度SonarQube解析を実行して確認してください

---

**生成日時**: {timestamp}  
**生成元**: sonarqube-web-api
"""

    # ファイルに書き込み
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    return filepath


def generate_markdown_files(
    severity_groups: Dict[str, List[Dict]],
    output_dir: str,
    sonarqube_url: str,
    project_key: str,
) -> List[str]:
    """
    全ての重大度別Markdownファイルを生成

    Args:
        severity_groups: 重大度別にグループ化されたissue
        output_dir: 出力ディレクトリ
        sonarqube_url: SonarQubeのURL
        project_key: プロジェクトキー

    Returns:
        List[str]: 生成されたファイルパスのリスト
    """
    os.makedirs(output_dir, exist_ok=True)

    generated_files = []
    print(f"\nMarkdownファイルを生成中... (出力先: {output_dir})")

    for severity in ["BLOCKER", "CRITICAL", "MAJOR", "MINOR", "INFO"]:
        issues = severity_groups.get(severity, [])
        if issues:
            filepath = generate_markdown_file(
                severity, issues, output_dir, sonarqube_url, project_key
            )
            if filepath:
                generated_files.append(filepath)
                print(f"  ✓ {os.path.basename(filepath)} ({len(issues)}件)")

    return generated_files


def generate_summary_file(
    severity_groups: Dict[str, List[Dict]],
    output_dir: str,
    sonarqube_url: str,
    project_key: str,
) -> str:
    """
    サマリーファイルを生成

    Args:
        severity_groups: 重大度別にグループ化されたissue
        output_dir: 出力ディレクトリ
        sonarqube_url: SonarQubeのURL
        project_key: プロジェクトキー

    Returns:
        str: 生成されたファイルパス
    """
    filepath = os.path.join(output_dir, "summary.md")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 全issue数を計算
    total_count = sum(len(issues) for issues in severity_groups.values())

    # ルール別統計
    rule_counts = {}
    file_counts = {}
    type_counts = {}

    for issues in severity_groups.values():
        for issue in issues:
            # ルール別
            rule = issue.get("rule", "N/A")
            rule_counts[rule] = rule_counts.get(rule, 0) + 1

            # ファイル別
            component = issue.get("component", "N/A")
            file_counts[component] = file_counts.get(component, 0) + 1

            # タイプ別
            issue_type = issue.get("type", "N/A")
            type_counts[issue_type] = type_counts.get(issue_type, 0) + 1

    # Top 10を取得
    top_rules = sorted(rule_counts.items(), key=lambda x: x[1], reverse=True)[:10]
    top_files = sorted(file_counts.items(), key=lambda x: x[1], reverse=True)[:10]

    content = f"""# SonarQube Issues サマリー

## 📊 全体統計

| 重大度 | 件数 | ファイル |
|--------|------|----------|
| 🔴 BLOCKER | {len(severity_groups['BLOCKER'])}件 | [issues_BLOCKER.md](./issues_BLOCKER.md) |
| 🟠 CRITICAL | {len(severity_groups['CRITICAL'])}件 | [issues_CRITICAL.md](./issues_CRITICAL.md) |
| 🟡 MAJOR | {len(severity_groups['MAJOR'])}件 | [issues_MAJOR.md](./issues_MAJOR.md) |
| 🔵 MINOR | {len(severity_groups['MINOR'])}件 | [issues_MINOR.md](./issues_MINOR.md) |
| ⚪ INFO | {len(severity_groups['INFO'])}件 | [issues_INFO.md](./issues_INFO.md) |
| **合計** | **{total_count}件** | - |

## 🎯 推奨対応順序

1. **最優先**: [issues_BLOCKER.md](./issues_BLOCKER.md) ({len(severity_groups['BLOCKER'])}件)
2. **高優先**: [issues_CRITICAL.md](./issues_CRITICAL.md) ({len(severity_groups['CRITICAL'])}件)
3. **中優先**: [issues_MAJOR.md](./issues_MAJOR.md) ({len(severity_groups['MAJOR'])}件)
4. **低優先**: [issues_MINOR.md](./issues_MINOR.md) ({len(severity_groups['MINOR'])}件)
5. **情報**: [issues_INFO.md](./issues_INFO.md) ({len(severity_groups['INFO'])}件)

## 📈 統計情報

### ルール別Top 10

| ルール | 件数 |
|--------|------|
"""

    for rule, count in top_rules:
        content += f"| `{escape_markdown(rule)}` | {count}件 |\n"

    content += """
### ファイル別Top 10

| ファイル | 件数 |
|----------|------|
"""

    for file, count in top_files:
        content += f"| `{escape_markdown(file)}` | {count}件 |\n"

    content += """
### タイプ別

| タイプ | 件数 |
|--------|------|
"""

    for issue_type, count in sorted(type_counts.items(), key=lambda x: x[1], reverse=True):
        content += f"| {issue_type} | {count}件 |\n"

    content += f"""
## 💡 AIツールでの活用方法

### Claude Code / Cursor での使用例

1. **全体を把握する**
   ```
   このsummary.mdを読み込んで、全体の状況を教えてください。
   ```

2. **重大度の高いものから対応**
   ```
   issues_BLOCKER.mdとissues_CRITICAL.mdを読み込んで、
   これらの問題を全て解決するための修正コードを提案してください。
   ```

3. **特定のファイルに集中**
   ```
   [特定のファイル名]に関連するissueを全て解決してください。
   ```

4. **特定のルールに集中**
   ```
   [特定のルール]に該当するissueを全て解決してください。
   ```

---

## 📝 プロジェクト情報

- **プロジェクトキー**: {project_key}
- **SonarQube URL**: {sonarqube_url}
- **エクスポート日時**: {timestamp}

---

**生成元**: sonarqube-web-api
"""

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"  ✓ summary.md")

    return filepath
