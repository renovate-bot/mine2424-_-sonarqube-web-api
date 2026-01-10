#!/usr/bin/env python
"""
SonarQube Issues エクスポートスクリプト

SonarQubeから全てのissueを取得し、重大度別にMarkdownファイルとして保存します。
"""

import argparse
import os
import sys
from datetime import datetime
from dotenv import load_dotenv

from utils import (
    create_sonarqube_client,
    fetch_all_issues,
    group_issues_by_severity,
    generate_markdown_files,
    generate_summary_file,
)


def main():
    """メイン処理"""
    # コマンドライン引数のパース
    parser = argparse.ArgumentParser(
        description="SonarQubeのissueをMarkdownファイルにエクスポート"
    )
    parser.add_argument(
        "--output-dir",
        default="output",
        help="出力ベースディレクトリ（デフォルト: output）",
    )
    parser.add_argument(
        "--severity",
        choices=["BLOCKER", "CRITICAL", "MAJOR", "MINOR", "INFO"],
        help="特定の重大度のみエクスポート",
    )
    parser.add_argument(
        "--no-timestamp",
        action="store_true",
        help="タイムスタンプディレクトリを作成しない",
    )
    args = parser.parse_args()

    # タイムスタンプ付きディレクトリを作成
    if args.no_timestamp:
        output_dir = args.output_dir
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_dir = os.path.join(args.output_dir, timestamp)

    # 環境変数を読み込む
    load_dotenv()

    url = os.getenv("SONARQUBE_URL")
    token = os.getenv("SONARQUBE_TOKEN")
    project_key = os.getenv("SONARQUBE_PROJECT_KEY")

    # 必須環境変数のチェック
    if not url or not token or not project_key:
        print("エラー: 以下の環境変数を設定してください:")
        if not url:
            print("  - SONARQUBE_URL")
        if not token:
            print("  - SONARQUBE_TOKEN")
        if not project_key:
            print("  - SONARQUBE_PROJECT_KEY")
        sys.exit(1)

    print("=" * 60)
    print("SonarQube Issues エクスポート")
    print("=" * 60)
    print(f"プロジェクト: {project_key}")
    print(f"SonarQube URL: {url}")
    print(f"出力ディレクトリ: {output_dir}")
    if args.severity:
        print(f"フィルタ: {args.severity}のみ")
    print("=" * 60)

    try:
        # SonarQubeクライアントを作成
        print("\n1. SonarQubeに接続中...")
        sonar = create_sonarqube_client(url, token)
        print("✓ 接続成功")

        # 全issueを取得
        print("\n2. Issueを取得中...")
        all_issues = fetch_all_issues(sonar, project_key)

        if not all_issues:
            print("\n⚠ issueが見つかりませんでした")
            sys.exit(0)

        # 重大度別にグループ化
        print("\n3. 重大度別にグループ化中...")
        severity_groups = group_issues_by_severity(all_issues)

        # 特定の重大度のみフィルタ
        if args.severity:
            severity_groups = {
                args.severity: severity_groups.get(args.severity, [])
            }

        # Markdownファイルを生成
        print("\n4. Markdownファイルを生成中...")
        generated_files = generate_markdown_files(
            severity_groups, output_dir, url, project_key
        )

        # サマリーファイルを生成
        summary_file = generate_summary_file(
            severity_groups, output_dir, url, project_key
        )

        # 完了メッセージ
        print("\n" + "=" * 60)
        print("✓ エクスポート完了!")
        print("=" * 60)
        print(f"\n出力ディレクトリ: {output_dir}")
        print(f"\n生成されたファイル:")
        for filepath in generated_files:
            print(f"  - {os.path.basename(filepath)}")
        print(f"  - {os.path.basename(summary_file)}")
        print(f"\n合計: {len(generated_files) + 1}ファイル")
        print("\n次のステップ:")
        print(f"  1. {os.path.join(output_dir, 'summary.md')} を確認")
        print("  2. 重大度の高いファイルから順にAIツールで読み込む")
        print("  3. AIに問題の解決を依頼")
        print("=" * 60)

    except Exception as e:
        print(f"\nエラーが発生しました: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
