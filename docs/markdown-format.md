# Markdown フォーマット仕様

## 概要

SonarQubeから取得したissueをAIツール（Claude Code、Cursor等）が理解しやすい形式でMarkdownファイルに出力します。

## ファイル命名規則

### 重大度別ファイル

```
output/issues_<SEVERITY>.md
```

- `issues_BLOCKER.md` - ブロッカー（最重要）
- `issues_CRITICAL.md` - クリティカル（重大）
- `issues_MAJOR.md` - メジャー（主要）
- `issues_MINOR.md` - マイナー（軽微）
- `issues_INFO.md` - 情報レベル

### サマリーファイル

```
output/summary.md
```

全体の統計情報と各ファイルへのリンクを含む。

## ファイル構造

### 1. ヘッダーセクション

```markdown
# SonarQube Issues - [SEVERITY]

> このファイルには、SonarQubeから取得した[SEVERITY]レベルのissueが含まれています。
> AIツールでこのファイルを読み込み、問題の解決を支援してもらうことができます。

## 📊 概要

| 項目 | 内容 |
|------|------|
| **重大度** | [SEVERITY] |
| **総issue数** | [COUNT]件 |
| **プロジェクト** | [PROJECT_KEY] |
| **エクスポート日時** | [TIMESTAMP] |
| **SonarQube URL** | [SONARQUBE_URL] |

## 🎯 優先度

[SEVERITY]レベルのissueは[優先度の説明]です。

- **BLOCKER**: 本番環境に影響を与える可能性がある重大な問題。最優先で対応が必要。
- **CRITICAL**: セキュリティ上の問題や重大なバグ。早急な対応が必要。
- **MAJOR**: 主要な問題。計画的に対応すべき。
- **MINOR**: 軽微な問題。時間があるときに対応。
- **INFO**: 情報レベル。改善提案やベストプラクティスの提示。

---
```

### 2. Issue詳細セクション

各issueは以下の形式で記載します：

```markdown
## Issue [番号]: [ルール名]

### 📋 基本情報

| 項目 | 内容 |
|------|------|
| **Issue Key** | `[KEY]` |
| **ルール** | `[RULE]` |
| **重大度** | `[SEVERITY]` |
| **状態** | `[STATUS]` |
| **タイプ** | `[TYPE]` |
| **作成日** | `[CREATION_DATE]` |
| **更新日** | `[UPDATE_DATE]` |

### 🔍 問題の説明

[MESSAGE]

### 📁 ファイル情報

- **ファイルパス**: `[COMPONENT]`
- **行番号**: `[LINE]` ([START_LINE]行目から[END_LINE]行目)
- **関数/メソッド**: `[FUNCTION_NAME]` (取得可能な場合)

### 📖 ルールの詳細

**ルールキー**: `[RULE_KEY]`

[RULE_DESCRIPTION]

**なぜこれが問題なのか**:
[RULE_WHY]

**どのように修正するか**:
[RULE_HOW_TO_FIX]

### 💡 推奨される対応

1. [修正方法1]
2. [修正方法2]
3. [修正方法3]

### ⏱️ 技術的負債

- **修正時間（見積もり）**: [EFFORT] (例: 5分、30分、1時間)
- **負債**: [DEBT]

### 🏷️ タグ

[TAG1], [TAG2], [TAG3]

### 🔗 関連リンク

- [SonarQubeでこのissueを見る]([SONARQUBE_URL]/project/issues?id=[PROJECT_KEY]&open=[ISSUE_KEY])
- [ルールの詳細を見る]([SONARQUBE_URL]/coding_rules?open=[RULE_KEY])

---
```

### 3. フッターセクション

```markdown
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

**生成日時**: [TIMESTAMP]  
**生成元**: sonarqube-web-api
```

## サマリーファイル（summary.md）の構造

```markdown
# SonarQube Issues サマリー

## 📊 全体統計

| 重大度 | 件数 | ファイル |
|--------|------|----------|
| 🔴 BLOCKER | [COUNT]件 | [issues_BLOCKER.md](./issues_BLOCKER.md) |
| 🟠 CRITICAL | [COUNT]件 | [issues_CRITICAL.md](./issues_CRITICAL.md) |
| 🟡 MAJOR | [COUNT]件 | [issues_MAJOR.md](./issues_MAJOR.md) |
| 🔵 MINOR | [COUNT]件 | [issues_MINOR.md](./issues_MINOR.md) |
| ⚪ INFO | [COUNT]件 | [issues_INFO.md](./issues_INFO.md) |
| **合計** | **[TOTAL]件** | - |

## 🎯 推奨対応順序

1. **最優先**: [issues_BLOCKER.md](./issues_BLOCKER.md) ([COUNT]件)
2. **高優先**: [issues_CRITICAL.md](./issues_CRITICAL.md) ([COUNT]件)
3. **中優先**: [issues_MAJOR.md](./issues_MAJOR.md) ([COUNT]件)
4. **低優先**: [issues_MINOR.md](./issues_MINOR.md) ([COUNT]件)
5. **情報**: [issues_INFO.md](./issues_INFO.md) ([COUNT]件)

## 📈 統計情報

### ルール別Top 10

| ルール | 件数 | 重大度 |
|--------|------|--------|
| [RULE_1] | [COUNT]件 | [SEVERITY] |
| [RULE_2] | [COUNT]件 | [SEVERITY] |
| ... | ... | ... |

### ファイル別Top 10

| ファイル | 件数 |
|----------|------|
| [FILE_1] | [COUNT]件 |
| [FILE_2] | [COUNT]件 |
| ... | ... |

### タイプ別

| タイプ | 件数 |
|--------|------|
| BUG | [COUNT]件 |
| VULNERABILITY | [COUNT]件 |
| CODE_SMELL | [COUNT]件 |
| SECURITY_HOTSPOT | [COUNT]件 |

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

## 🔄 更新履歴

| 日時 | 総issue数 | 変更内容 |
|------|-----------|----------|
| [TIMESTAMP] | [TOTAL]件 | 初回エクスポート |

---

## 📝 プロジェクト情報

- **プロジェクトキー**: [PROJECT_KEY]
- **SonarQube URL**: [SONARQUBE_URL]
- **エクスポート日時**: [TIMESTAMP]

---

**生成元**: sonarqube-web-api
```

## データマッピング

### SonarQube API レスポンスからMarkdownへのマッピング

| API フィールド | Markdown表示 | 説明 |
|---------------|-------------|------|
| `key` | Issue Key | issueの一意識別子 |
| `rule` | ルール | 違反しているルール |
| `severity` | 重大度 | BLOCKER/CRITICAL/MAJOR/MINOR/INFO |
| `status` | 状態 | OPEN/CONFIRMED/REOPENED/RESOLVED/CLOSED |
| `type` | タイプ | BUG/VULNERABILITY/CODE_SMELL/SECURITY_HOTSPOT |
| `message` | 問題の説明 | issueの説明文 |
| `component` | ファイルパス | 問題が発生しているファイル |
| `line` | 行番号 | 問題が発生している行 |
| `textRange.startLine` | 開始行 | 問題の開始行 |
| `textRange.endLine` | 終了行 | 問題の終了行 |
| `effort` | 修正時間 | 見積もり修正時間 |
| `debt` | 技術的負債 | 負債の量 |
| `tags` | タグ | 関連タグ |
| `creationDate` | 作成日 | issueが作成された日時 |
| `updateDate` | 更新日 | issueが更新された日時 |

## 特殊文字のエスケープ

Markdownファイル生成時に以下の文字をエスケープします：

- `|` → `\|` (テーブル内)
- `` ` `` → `` \` `` (コードブロック外)
- `*` → `\*` (強調外)
- `_` → `\_` (強調外)
- `[` → `\[` (リンク外)
- `]` → `\]` (リンク外)

## ファイルサイズの考慮

- 1ファイルあたりの推奨最大サイズ: 10MB
- issueが多い場合は、さらに分割（例: `issues_MAJOR_part1.md`, `issues_MAJOR_part2.md`）

## 文字エンコーディング

- **エンコーディング**: UTF-8
- **改行コード**: LF (`\n`)
- **BOM**: なし

## まとめ

このフォーマット仕様に従うことで、AIツールが理解しやすく、人間にも読みやすいMarkdownファイルを生成できます。
