# 管理者向けトラブルシューティング

## テンプレート・利用枠・ポリシー

- 手動作成した専用 RG を選択し、`infra/azuredeploy.json` 本体を **Load file** で読み込んだか確認します。
- RG の **Deployments / Activity log** で失敗した operation、provider registration、lock、
  Policy、Japan East の固定モデルと Search Basic の利用枠を確認します。
- Bicep と生成 JSON の一致、確認済みモデル・image・source の既定値を
  [配布ガイド](prerequisites.md)と照合します。別リージョン・モデルに切り替えません。

## 初期化処理

1. Deployment Scripts の **Overview / Logs** で、source 取得、依存関係、
   Search seed、評価データ・rubric の準備、validation のどこが失敗したかを特定します。
2. `participantObjectIdOverride` と対象参加者、role scope を確認します。
   bootstrap identity と参加者は別です。403 を広い権限の追加で回避しません。
3. 同じ RG と確認済み入力で修復します。初期化を意図的に再実行する場合だけ `bootstrapRunId` を変更します。
4. 全体が **Succeeded** になり、`workshopContext.setup_status = complete` と
   `source_revision` が一致することを確認します。

`DeploymentScriptOperationFailed` の詳細が `403 KeyBasedAuthenticationNotPermitted` の場合は、
初期化用 Deployment Script が補助 Storage の共有キーで認証できていません。
Search や Foundry の RBAC とは別の問題です。補助 Storage に適用された設定と組織ポリシーを確認し、
管理者が除外を承認している場合に限り、[初期化用ポリシー除外の適用条件](prerequisites.md#初期化用のポリシー除外を承認した場合)
に従います。承認を確認できなければ除外を有効にせず、初期化を中断します。

失敗時に自動 rollback されるとは限りません。以前の成功を今回の成功とみなさず、
部分リソースも確認します。ログの保持・再試行・一時実行基盤の詳細は
[infra/README.md](../../infra/README.md) を参照してください。

## Application Insights の自動アラート

ハンズオンでは **トレース収集・閲覧だけを使い、自動アラートは演習の対象外**とします。
テンプレートはアラートルールや通知先を作成しません。トレース収集には
`Microsoft.Insights` と `Microsoft.OperationalInsights` を使い、
`Microsoft.AlertsManagement` の登録は参加条件に含めません。
`admin-preflight.sh` もこの provider を検査・警告・登録しません。

ただし、これは **Azure 側の既定アラートの自動作成を停止する設定ではありません**。
Application Insights の作成時には、Azure が Failure Anomalies アラートを別途作成します。
`Failure-Anomalies-Alert-Rule-Deployment-*` だけが `MissingSubscriptionRegistration` で失敗し、
`Microsoft.AlertsManagement` の未登録を示した場合は、ハンズオン本体とは分けて確認します。
本体の deployment が **Succeeded**、`workshopContext.setup_status = complete`、
さらに Lab 10 で使うトレースが記録・閲覧できることを確認してください。

この演習のために provider を追加登録したり、アラートを再作成したりする必要はありません。
すでに作成済みのアラートや登録済み provider は、この変更では無効化・削除・登録解除しません。
既定アラートの通知も止める必要がある場合は、管理者が対象ルールを特定し、別途無効化します。
履歴を消して失敗を隠したり、参加者・bootstrap identity の権限を広げたりしません。

[既定アラートの作成と管理（Microsoft Learn）](https://learn.microsoft.com/azure/azure-monitor/alerts/proactive-failure-diagnostics#managing-failure-anomalies-alert-rules)
を参照してください。

## GitHub の共通教材と Notebook

| 症状 | 確認すること |
|---|---|
| assets が取得できない | 配布参照先が公開され、bootstrap / 共通教材の revision が互換か |
| Skill を登録できない | PC の ZIP を選び、直下に `SKILL.md` があるか |
| OpenAPI が別 API を呼ぶ | `servers[0].url` が本人の `travelApiBaseUrl` と一致するか |
| カーネルが出ない | **Select Kernel > Jupyter Kernel...** と post-create の成功を確認。既存のホスト環境を変更しない |
| CLI 認証エラー | Notebook と同じコンテナーで本人が Azure CLI にサインインしたか |
| context 取得が失敗 | subscription / RG、成功した schema `2.0` の `workshopContext`、読み取り権限を確認 |
| deployment 候補が複数 | 対象を確認してから、管理者が `configure_workshop.py --deployment <name>` を指定。推測しない |
| context の対象違い | 別環境の設定を上書きせず、現在の checkout と目的の環境を確認 |

操作は [Codespaces の共通手順](../participant/environments/codespaces.md#共通手順)を使います。
API key、手動 token の注入、認証情報の共有で代替しません。

## 削除に失敗した場合

[Lab 10](../../labs/10-observability-cleanup.md) の順に、保存、Hosted Agent versions の削除、
Codespace の停止・削除を確認してから、Azure Portal で本人の専用 RG を削除します。
削除中は再送せず、失敗時は **Activity log**、lock、deny assignment を確認します。
**Resource groups** 一覧から消えたことまで確認し、deployment history の削除だけで完了にしません。

## 検証結果の扱い

実 UI の検証では Azure Portal、Foundry Portal、Codespaces / VS Code の操作結果を確認します。
CI、SDK 単体の成功や simulated JSON を、未実施の UI 操作の成功とみなしません。
アカウント固有の情報・私的証跡は repository に保存しません。
