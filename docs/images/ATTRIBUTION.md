# 画像・アイコンの出典

Microsoft と Azure の製品名・ロゴの商標は Microsoft に帰属します。
この教材での使用は、Microsoft による推奨を意味しません。

## Microsoft Learn の画像

次の画面画像は
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
のライセンスに基づいて掲載しています。

| 教材の画像 | Microsoft Learn の出典 | 変更 |
|---|---|---|
| `lab09-delete-resource-group.png` | [共通のリソースグループ削除手順](https://github.com/MicrosoftDocs/azure-docs/blob/main/includes/alt-delete-resource-group.md) | なし |

一般的なリソースグループ削除の例であり、このハンズオンで削除を実行した証拠ではありません。

## 演習環境の Portal 画像

| 教材の画像 | 撮影した画面 | 変更 |
|---|---|---|
| `lab01-template-succeeded.png` | Azure Portal のデプロイ Overview：Your deployment is complete | 切り抜き、デプロイ・サブスクリプション・RG・時刻・相関情報のマスク、完了表示の強調 |
| `lab02-create-agent-harness-off.png` | ユーザー提供の英語版 New Foundry：Create an agent | Agent name の入力値、未選択の Use the Microsoft Copilot harness、Create agent and open playground を赤枠で強調 |
| `lab03-knowledge-home.png`、`lab03-knowledge-base.png`、`lab03-save-knowledge-base.png` | 2026 年 12 月 15 日の英語版 New Foundry（ダークモード）：Knowledge の作成入口、取得品質の設定、2 ソースの状態 | 範囲を切り抜き、作成ボタン、設定値、状態を赤枠で強調 |
| `lab03-knowledge-source.png` | ユーザー提供の英語版 New Foundry（ダークモード）：`travel-rules-source-lab` の検索インデックス設定 | なし |
| `lab03-remove-direct-search.png` | 2026 年 12 月 15 日の英語版 New Foundry（ダークモード）：Playground の Azure AI Search のアクション | メニューを切り抜き、直接検索ツールだけを外す Remove を赤枠で強調 |
| `lab04-toolboxes-tab.png`、`lab04-openapi-form.png` | 2026 年 12 月 15 日の英語版 New Foundry（ダークモード）：Toolbox 作成入口、Anonymous OpenAPI のツール設定 | 範囲を切り抜き、操作と設定欄を赤枠で強調。環境固有の URL を含む OpenAPI スキーマは掲載範囲外 |
| `lab04-create-openapi-connection.png` | ユーザー提供の英語版 New Foundry（ダークモード）：Create OpenAPI connection | 3 つの設定項目を赤枠で強調し、Target URL の値を不透明なマスクで隠す |
| `lab04-connect-toolbox.png` | 2026 年 12 月 15 日の英語版 New Foundry（ダークモード）：未送信の MCP 接続設定 | ダイアログだけを撮影し、認証欄を赤枠で強調。環境固有の endpoint は未入力 |
| `lab04-approve-toolbox.png`、`lab04-batch-approval-setting.png` | 2026 年 12 月 15 日の英語版 New Foundry（ダークモード）：見積もりチャットの Approve メニュー、再読み込み後の最新 Active バージョン | メニューを切り抜き、選択項目と Active を赤枠で強調。バージョンの時刻はマスク |
| `lab04-toolbox-included.png`、`lab04-skill-environment.png` | 旧教材の日本語版 New Foundry：スキルを含む Toolbox と旧 Skill 設定。本編の現行手順には未掲載 | 設定欄を切り抜き、赤枠で強調 |
| `lab06-target-settings.png`、`lab06-optimizer-criteria.png` | 2026 年 12 月 15 日の英語版 New Foundry（ダークモード）：Optimizer の対象設定、rubric のしきい値 | 設定欄を切り抜き、操作箇所を赤枠で強調。撮影したウィザードでは最適化ジョブを送信していない |
| `lab06-existing-data.png` | 2026 年 12 月 15 日の英語版 New Foundry（ダークモード）：Lab 1 のカスタムテンプレートが登録した Dataset を Lab 6 のウィザードで選択 | 見出しと対象行の名前・バージョンだけを切り抜き、選択欄を赤枠で強調。作成者、時刻、ほかの行は掲載外 |
| `lab07-toolbox-set-default.png` | 2026 年 12 月 14 日の日本語版 New Foundry：検証用 Toolbox で v2 を既定値に設定した後のバージョンメニュー | 分離した Playwright セッションでメニューだけを撮影し、バージョンの保存時刻をマスク |

Lab 3・4 の 2026 年 12 月 15 日の画像は、撮影専用の Azure 環境を使い、分離した Playwright セッションで撮影しました。

Lab 1 の画像は、過去のデプロイで実際に撮影したもので、Portal の完了表示を説明するために使います。
現在の GitHub / Codespaces リビジョンをデプロイ・検証した証拠ではありません。

## 構成図

`azure-architecture-01.png` と `azure-architecture-02.png` は、この教材のために作成した構成図です。
[編集用 PowerPoint](../diagrams/azure-architecture.pptx)をデスクトップ版 PowerPoint で描画しています。
再生成用の [概要図 JSON](../diagrams/azure-architecture.json) と
[デプロイ・初期化図 JSON](../diagrams/azure-architecture-deployment.json)、
[使用した SVG の取得元とハッシュ](../diagrams/azure-icons/manifest.json)を保持しています。

| アイコン集 | バージョン | 使用したアイコン |
|---|---|---|
| [Azure architecture icons](https://learn.microsoft.com/azure/architecture/icons/) | Azure Public Service Icons V24、2026 年 7 月。2026-09-19 取得 | Foundry Agent Service、Foundry IQ、Foundry Project、Foundry Models、Azure AI Search、Container Apps、Application Insights、Log Analytics、ブラウザー、テンプレート、リソースグループ |

Microsoft は、リンク先の条件に基づき、構成図・研修資料・文書でのアイコンの使用を許可しています。
元の SVG アイコンの内容は変更せずに埋め込み、縦横比を保って表示しています。
図の構成は Microsoft の参照アーキテクチャ、製品画面の撮影、推奨、デプロイ証跡を表すものではありません。
参加者・Toolbox・初期化処理・完了出力の記号は製品ロゴではなく、PowerPoint の汎用図形です。

旧 `azure-architecture.svg` と [draw.io データ](../diagrams/azure-architecture.drawio)は更新前の履歴です。
これらは Azure Public Service Icons V24 に加えて、
[Microsoft Entra architecture icons](https://learn.microsoft.com/entra/architecture/architecture-icons)
（2023 年 10 月）の Microsoft Entra ID アイコンを使用しています。

`workshop-architecture.svg` と `workshop-learning-flow.svg` も教材独自の説明図です。
編集用の `.excalidraw` を保持しており、製品画面や実行証跡とは区別します。
