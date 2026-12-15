# Lab 2 — Prompt Agent と Azure AI Search（20分）

## ゴール

Microsoft Foundry Portal で、後続 Lab の knowledge と tool を接続する Prompt Agent
`contoso-travel-assistant` を作成し、Azure AI Search tool で社内規程を検索できるように
します。

Microsoft Foundry Agent Service には、次の 2 種類の Agent があります。

- **Prompt Agent**：指示、モデル、tool を設定すると、コードやインフラを管理せずに
  Foundry 上で実行できる Agent
- **Hosted Agent**：独自のコードやフレームワークで実装し、Foundry が managed endpoint、
  scaling、identity を備えた container として実行する Agent

参考：[What is Microsoft Foundry Agent Service? — Agent types](https://learn.microsoft.com/en-us/azure/foundry/agents/overview#agent-types)

この Lab では、Portal から **Prompt Agent** を構築し、「何をする担当か」を指示文で
設定します。その後、利用条件をまとめた検索用データ（index）を直接検索する
Azure AI Search tool を接続します。Lab 3 では Foundry IQ に切り替えて検索範囲を広げ、
Lab 4 では費用を計算する機能を追加します。

> [!WARNING]
> 検索とモデルの呼び出しには料金が発生します。教材の合成データと質問例を使います。

## 始める前に

Lab 1 の custom template / Deployment Scripts / validation が成功したことを確認し、
`foundryPortalUrl` から自分の Foundry project を開きます。
以後、同じ `contoso-travel-assistant` を編集して機能を追加します。
Lab ごとに別の Agent を作る必要はありません。
Labs 2〜6 ではこの 1 つの Prompt Agent を育てます。Labs 7〜9 は別の Agent を
作り直すのではなく、ここから先で準備する remote resources をコードから再利用します。

## 使用する値

Lab 1 のデプロイの **Outputs > resourceOutputs** で、
`foundry_project_name`、`primary_model_deployment_name`、
`search_service_name` を確認します。direct search index は
`contoso-travel-policy` です。各項目の `value` を使います。

## 1. Prompt Agent を作成する

1. Microsoft Foundry Portal で対象 project を開きます。
2. 上部の **Build** を開き、左側の **Agents** を選択します。
3. **New agent** を選択します。

![Build > Agents から New agent を作成する](../docs/images/lab02-agent-list.png)

4. **Build an agent** を選択します。
5. **Agent name** の自動入力された名前を `contoso-travel-assistant` に置き換えます。
6. **Use the Microsoft Copilot harness** が表示された場合は、チェックを外します。
7. **Create agent and open playground** を選択します。**Create** と表示される場合は、
   そちらを選択します。

![Agent name に contoso-travel-assistant を入力し、Use the Microsoft Copilot harness のチェックを外して Create agent and open playground を選択する](../docs/images/lab02-create-agent-harness-off.png)

プロジェクトのホームに **Build an agent > Create an agent** がある場合は、そこからも
作成画面を開けます。ハーネスの有無は作成時に決まり、バージョンを追加しても切り替えられません。
Lab 6 の Agent Optimizer はハーネスなしの Prompt Agent が対象です。

- 参考 : [Microsoft Copilot ハーネスを使う Prompt Agent の作成](https://learn.microsoft.com/azure/foundry/agents/how-to/use-tools-skills-copilot-harness#create-an-agent)
- 参考 : [Prompt Agent の最適化の前提条件](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-optimize-prompt-agent)

## 2. 作成済みのモデルを選択する

1. 設定欄の **Model** を開きます。
2. **Deployments** の中から、`primary_model_deployment_name` （通常は `gpt-5.6-luna`）の値を選択します。

![Deployments にある gpt-5.6-luna を選択する](../docs/images/lab02-model-deployment.png)

## 3. 自動追加された Web search を外す

新規 Agent に **Web search** が追加されている場合があります。
このハンズオンでは用意した規程と API だけを使うため、質問を送る前に外します。

> [!NOTE]
> Web search が Agent 名付きの Toolbox の中にあり、**Remove** を選べない場合は、
> その Toolbox の **Actions > Opt out** で、ツールを Agent に直接接続する表示へ切り替えます。
> 確認画面にツールが残ることが示されたら **Opt out** を選びます。Toolbox 自体は削除しません。
> この操作の対象は新規 Agent に既定で付く Toolbox です。Lab 4 では別に作る共有 Toolbox に接続します。

1. **Tools** の **Web search** 行の右端にある **Actions for Web search** を開きます。
2. **Remove** を選択します。

![Web search の Actions から Remove を選択する](../docs/images/lab02-remove-web-search.png)

Tools に Web search がなければ操作は不要です。**Guardrail** など、ほかの設定は
変更しません。

## 4. Instructions を設定する

**Instructions** に次を貼り付けます。

```text
あなたは Contoso 社の社内向け出張・経費アシスタントです。
出張・経費に関する質問へ、日本語で簡潔に回答してください。

接続された knowledge または tool がある場合は、必ずそれを使って確認してください。
規程を参照した回答には出典を付け、確認できない値は推測しないでください。
Travel Ops tool の都市名には、Tokyo、Osaka、New York のような英語の canonical name を
渡してください。
予約や承認を実行したとは表現せず、シミュレーションであることを明示してください。
```


## 5. Azure AI Search tool を接続する

このハンズオンの Search は **Basic** です。Lab 1 が seed した index を選択します。
Search SKU を変更したり、直接検索の手順を別経路に置き換えたりしません。

1. **Tools > Add > Add tools** を選択します。

![Tools の Add から Add tools を選ぶ](../docs/images/lab03-add-tools.png)

2. **Configured** の **Azure AI search** を選び、**Add tool** を選択します。

![Azure AI search を選んで追加する](../docs/images/lab03-select-ai-search.png)

これは Lab 1 が作成した、**Microsoft Entra ID 認証の Azure AI Search connection** を
使う設定です。API key は使いません。

3. **Azure AI Search connection** を開き、`search_service_name` の値
  （`srch-fdyws-...`）を選択します。**Connect to new resource** は使いません。

![接続欄で自分の Search service を選択する](../docs/images/lab03-search-connection.png)


4. `contoso-travel-policy` を選択し、**Add** します。

![policy index を選択する](../docs/images/lab03-ai-search-picker.png)

**Save** で Agent を保存します。

> [!NOTE]
> ツールの API で指定を省略した場合の公式既定値は `vector_semantic_hybrid`・上位 5 件です。
> ただし、2026 年 12 月時点で新しい Foundry Portal にてこの手順を実行したときは、保存された Agent 定義が
> `query_type = simple`、`top_k = 5` でした。

- 参考 : [Azure AI Search ツールのパラメーターと既定値](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search#configure-tool-parameters)

## 6. Direct search と citation を確認する

**Playground > New chat** で、次の質問を送ります。

```text
東京から大阪へ日帰り出張する場合、食事の日当はいくらですか?
```

回答の金額と、回答下部に表示される番号付きの citation を確認し、
[日当・食事規程](../data/policies/04-per-diem-meals.md)と見比べます。
Search service のトップ URL が開く場合は
[引用のトラブルシューティング](../docs/participant/troubleshooting.md#引用リンク)
を確認してください。


この確認後、もう一度 **New chat** を選び、複数の規程に根拠が分かれている比較用質問を
送ります。

```text
片道12時間の国際線を出発2日前にビジネスクラスで予約したいです。
直前予約として添付が必要なもの、ビジネスクラスの承認者と順序、
申請に使う機能名、申請から承認完了までの標準最大営業日数をまとめてください。
```

次の 4 項目について、回答に値があるかだけでなく、対応する citation があるかを
記録します。この結果は Lab 3 で Foundry IQ と比較します。

| 確認項目 | 根拠文書 |
|---|---|
| 直前予約で添付するもの | [フライト規程](../data/policies/02-flights.md) |
| 承認者と順序 | [承認プロセス規程](../data/policies/09-approval-process.md) |
| 申請に使う機能 | [承認プロセス規程](../data/policies/09-approval-process.md) |
| 標準最大所要期間 | [承認プロセス規程](../data/policies/09-approval-process.md) |

`contoso-travel-policy` にはフライト規程が含まれますが、承認プロセス規程は
`contoso-travel-approval` に分けてあります。今は前者だけを接続しています。
回答に値が書かれていても、対応する資料で裏付けられなければ未取得として記録します。


## 完了チェック

- Agents の一覧に `contoso-travel-assistant` が表示される
- Agent の model と instructions が保存されている
- Tools に `contoso-travel-policy` を使う Azure AI Search が接続されている
- 食事日当の回答に金額と番号付きの citation があり、内部表現が本文に露出していない
- 比較用質問の 4 項目について、根拠の有無を記録している

Direct search では原則として、フライト規程にある 1 項目だけを根拠付きで回答できます。
続けて Foundry IQ を接続し、2 つの index を横断検索します。

<details>
<summary>回答後の確認ポイント</summary>

国内日帰りの食事日当は `1,500円` です。比較用質問では、Direct search が原則として
4 項目中 1 項目だけを根拠付きで回答します。生成文に値が含まれていても、citation が
なければ根拠付き回答には数えません。

</details>

## 次の Lab

[Lab 3 — Foundry IQ](03-rag-foundry-iq.md)
