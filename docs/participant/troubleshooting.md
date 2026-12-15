# 困ったとき

初期化が失敗したら Lab 2 へ進まず、エラー内容を管理者へ伝えてください。
実行中の処理を繰り返さず、認証コード・トークン・キーは共有しません。

| 症状 | 最初に確認すること |
|---|---|
| RG を作成できない | アカウント、サブスクリプション、作成権限。共有 RG で代用しません |
| テンプレートを読み込めない | 管理者指定の `azuredeploy.json` 本体か確認。HTML ページは読み込めません |
| デプロイ・初期化が失敗する | RG の **Deployments** と Deployment Scripts の **Logs** を確認。リージョン・モデルを変えず、管理者へ連絡 |
| 初期化のエラーに `KeyBasedAuthenticationNotPermitted` が出る | 補助 Storage の共有キー認証が許可されていません。[管理者向けの対処](../admin/troubleshooting.md#初期化処理)を共有し、除外を自分の判断で有効にしません |
| モデルや接続先が見つからない | Lab 1 の **Outputs > resourceOutputs** にある自分のプロジェクトを開いているか確認 |
| Codespace を作れない | GitHub アカウント、利用枠、組織の Codespaces ポリシーを確認 |
| カーネルが表示されない | **Select Kernel > Jupyter Kernel...** を確認。そこにもない場合は post-create の完了と[準備ガイド](environments/codespaces.md)を確認 |
| Notebook の出力が省略される | **Output is truncated** の **scrollable element** を選ぶ。セルを再実行して確認しない |
| Notebook で認証エラー | コンテナーの Terminal で Azure CLI にサインインしたか確認。Portal のログインだけでは使えません |
| 初回設定で対象が見つからない・曖昧になる | subscription ID / RG 名と **Succeeded** の deployment を確認。複数候補は管理者へ相談し、推測で選びません |
| 接続先の不一致で初回設定が止まる | 既存の `.workshop/context.json` と今回の対象を確認。別環境の設定を上書きして続けません |
| RG を削除できない | [Lab 10](../../labs/10-observability-cleanup.md) の順序と **Activity log** を確認。ロックなどは管理者へ相談 |

## Lab 4 の Toolbox

`travel-ops.openapi.json` は `servers[0].url` を **Outputs > travelApiBaseUrl** に置換してから、
JSON 全体を **OpenAPI 3.0+ schema** に貼り付けます。
404 や HTML が表示される場合は、リンク先と保存したファイルを管理者へ確認します。

| 症状 | 対処 |
|---|---|
| **Code Interpreter** または **Web Search** が **Included** にない | **Add > Add tool > Configured** で、不足しているツールを選びます。Code Interpreter は **Upload files** でファイルを選ばず **Attach**、Web Search は既定の **Search the web with Bing Search** のまま **Add** を押します。 |
| Toolbox の **Actions** に **Configure** がない | 検証した画面では正常です。Toolbox の **Edit** は名前・説明などの設定で、自動承認は [Lab 4 の Playground 手順](../../labs/04-tools-toolbox.md#6-playground-で-toolbox-の自動承認を設定する) で行います。 |
| **Always approve all tools** を選んだ後、同じチャットで `call_tool` の承認が出る | そのチャットは承認前の Agent バージョンで始まっています。承認を繰り返さず、再読み込みして **Version** で最新の **Active** を確認し、**New chat** で見積もってください。 |
| 新しいチャットでも承認が出る、または **Always approve all tools** が表示されない | `contoso-travel-toolbox-mcp` の承認設定が入った **Active** バージョンか確認します。確認できなければ Lab 5 へ進まず講師に相談します。 |
| 承認カードの操作が見積もりと違う | 承認せず、Toolbox の接続と質問を確認します。別の接続や一般業務のツールに **Always approve all tools** を適用しません。 |
| **Microsoft Entra** または **Project Managed Identity** が表示されない | 接続を作らず、Lab 1 の初期化と RBAC を講師に確認します。API キーや手動取得の bearer token で代用しません。 |
| 回答下部に **Traces** がない | **Build > Agents > contoso-travel-assistant > Traces** を開き、送信時刻が一致する会話を選びます。子スパンまで表示されない場合は、ツールの実行を確認できなかったことを記録します。 |

## Lab 7 の Skill と Toolbox

Skill は [Lab 7 の GitHub リンク](../../labs/07-copilot-harness-skills.md)から PC に保存した ZIP を
アップロードします。直下に `SKILL.md` がある ZIP を使い、Markdown 単体は選びません。

Toolbox の呼び出しが **403 (Forbidden)** の場合は、[Lab 7 の権限設定](../../instructor/runbook.md#lab-7-の権限設定)を確認します。
この Lab で作成した Agent の固有 ID に、対象プロジェクトの **Foundry User** が割り当てられているか、
割り当てから十分に時間が経っているかを確認してください。反映待ちの間は再送せず、
解消しない場合は、権限範囲を広げたり API キーで代用したりせず講師に相談します。

## 引用リンク

Lab 2 では Azure AI Search の検索条件は指定しません。
回答の金額だけでなく、適用条件と根拠資料も照合します。
検索結果の URL が Search 自体を開く場合は、`source_url` を管理者に確認してもらいます。
Foundry IQ の `mcp://searchindex/...` は内部の引用 ID です。
Web ページとして開くのではなく、**Traces** の文書 ID と教材の規程を照合します。
Portal の回答に `cite` の内部記号がそのまま残る場合は、引用表示の不一致として記録し、
**Traces** の取得文書と元資料を確認します。検索設定だけで表示が直るとは限らず、成功扱いにしません。

## 評価と最適化

**In progress** の間は再送しません。429・タイムアウトと、評価結果の **Fail** は区別します。
`content_filter` は保護機能による遮断です。Guardrail を弱めず、エラー内容を管理者へ共有します。
**No supported optimization model** と表示された場合も、別モデルを追加せず確認を依頼します。

## Lab 6 の最適化

| 症状 | 対処 |
|---|---|
| 最適化ウィザードを開けない | Microsoft Copilot ハーネスなしの Prompt Agent で、**Playground > Chat > Optimize > Choose a goal > Improve quality** を使います。 |
| **Select at least one comparison model** が表示され、**Next** を押せない | **Choose targets** で **Model** のチェックを外し、**Instruction** だけを選びます。候補数を増やす必要はありません。 |
| `contoso-travel-lab06-training` がない | 古いテンプレートでは事前登録されません。下の手順で 4 問の JSONL をアップロードします。 |
| Dataset に似た名前が並ぶ | `contoso-travel-lab06-training` を選び、プレビューで 4 行を確認します。Lab 5 の `contoso-travel-eval-live-subset` や旧教材用の `contoso-travel-optimizer-live-subset` は使いません。 |
| 最適化が **Failed** で候補が出ない | エラーと設定を記録し、baseline を維持します。候補がなければ、同点や悪化とは判定しません。 |
| 評価グループが分からない | **Evaluations** で `agent_optimization_eval_opt_…` を探します。たとえば実行 ID が `opt_abcd…` なら `agent_optimization_eval_opt_abcd` です。 |
| 候補の指示に規程値や想定回答が書き込まれている | スコアが上がっても採用しません。入力不足を無視する指示や、実際に予約・承認したと装う指示も同様です。 |

### 旧テンプレートで Lab 6 の Dataset がない場合

1. [lab06-optimizer-training.jsonl](../../data/eval/lab06-optimizer-training.jsonl) を PC に保存します。
2. ウィザードの **Data > Select dataset and criteria > Upload dataset** で **Upload new dataset** を開きます。
3. **New dataset name** に `contoso-travel-lab06-training` を入力します。**Choose file** で保存した JSONL を選び、**Upload** を押します。
4. Dataset が選択され、**Dataset preview** に 4 行表示されたことを確認して **Next** を押します。

ウィザードに **Upload dataset** がない場合は、**Data > Datasets > Create dataset > Upload dataset** で先に登録します。
**Dataset purpose** は **Evaluation** を選びます。

### 候補の Score details に 4 問が表示されない

**Score details** から開いた `candidate_1` だけで、候補の採点件数は判断できません。
同じ評価グループ内で、**Target が `candidate_1` と同じ `minibatch_…`** を開きます。
採点が分かれ、同じ `query` が複数行に出ることがあります。baseline と同じ版の
`minibatch` は、候補の結果に含めません。重複行を別の質問として数えず、採点が同点かも確認します。

各 Run の **query** と採点結果を照合します。**Raw JSON** で入力を確認する場合は、
`data_source.source.content` の `query` と `ground_truth` を見ます。
候補の Run を合わせても同じ 4 問がそろわない、または未採点がある場合は、総合点を比較しません。
見積もりの引数・金額や規程の根拠が採点理由だけでは分からない場合は、対象行の Conversation / Trace を開きます。

### 比較に必要な採点がそろわない

確認できた結果と未採点の理由を記録します。点数が上がるまで同じ最適化ジョブを繰り返しません。
講師と再評価を行う場合は、次の順で進めます。候補バージョンの作成から再評価までの通し操作は未検証です。

1. **Details > Agent configuration > Active version > Edit** で baseline の番号に配信先を固定します。
   Playground の **Version** 選択だけでは配信先は固定されません。固定できなければ作業を止めます。
2. 指示の差分を確認し、講師の了承を得て **Promote candidate > Promote to agent version** で
   検証用の版を作成します。配信先が baseline のままであることを確認します。
3. [Lab 5 の手順](../../labs/05-evaluation.md) に沿い、**Evaluations > Create** を開きます。
   **Target** で baseline と候補の番号を **Pin v…** で指定します。同じ
   `contoso-travel-lab06-training` のバージョン、**Contoso Travel Rubric**（しきい値 `0.6`）、
   **Judge model** `gpt-5.5`、**One time** を選びます。マッピングは Lab 5 の rubric の設定に揃えます。
4. **Review** で両バージョンと dataset を確認して 1 回だけ送信し、完了後に 4 問の採点結果を照合します。

[配信先の固定方法](https://learn.microsoft.com/azure/foundry/agents/how-to/configure-agent#traffic-routing) /
[Lab 6 に戻る](../../labs/06-optimization.md)

[準備に戻る：Lab 1](../../labs/01-setup.md)
