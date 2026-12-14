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
| `lab03-knowledge-home.png`、`lab03-knowledge-base.png`、`lab03-knowledge-source.png`、`lab03-save-knowledge-base.png` | 新 Microsoft Foundry：Knowledge の作成入口、保存済みの取得品質とインデックス、2 ソースの状態 | 範囲を切り抜き、作成ボタン、設定値、状態を赤枠で強調 |
| `lab03-remove-direct-search.png` | 新 Microsoft Foundry：Playground で以前の Agent バージョンを選択し、Azure AI Search のアクションを表示 | メニューを切り抜き、「削除」を強調。撮影中に削除は実行していない |
| `lab04-toolboxes-tab.png`、`lab04-openapi-form.png`、`lab04-toolbox-included.png` | 新 Microsoft Foundry：Toolbox 作成入口、保存済みの Anonymous OpenAPI 接続、含まれる項目と Tool Search | 範囲を切り抜き、設定を赤枠で強調。OpenAPI スキーマの環境固有の URL は掲載範囲外 |
| `lab04-connect-toolbox.png`、`lab04-skill-environment.png`、`lab04-batch-approval-setting.png` | 新 Microsoft Foundry：未送信の MCP 接続画面、保存済み Skill 設定、承認後に選ぶ Active バージョン | ダイアログや選択欄を切り抜いて強調。MCP の名前・endpoint は未入力、バージョンの時刻はマスク |

Lab 3・4 は 2026 年 12 月 14 日の日本語版 New Foundry を、日常利用と分けた Playwright セッションで撮影しました。
撮影のためにリソースを追加、設定を保存、または評価を再実行していません。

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
