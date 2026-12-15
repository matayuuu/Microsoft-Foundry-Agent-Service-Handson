# Lab 7 — Microsoft Copilot ハーネスで Toolbox の Skills を使う（20分）

## ゴール

[Lab 4](04-tools-toolbox.md) の Toolbox に Skills を追加し、Microsoft Copilot ハーネス付きの
Prompt Agent で出張費用を見積もります。Labs 4〜6 の Agent とツールだけのバージョンはそのまま残します。

## 1. Toolbox に Skills を追加する

1. **Build > Tools > Toolboxes > contoso-travel-toolbox** を開きます。
2. **Included > + Add > Add skill** から、次の 2 件を 1 件ずつ追加します。登録済みなら
   **Configured** から選びます。未登録なら **New skill > Upload skill** で、PC に保存した ZIP を展開せずにアップロードします。

   | Skill ZIP | 用途 |
   |---|---|
   | [travel-estimation.zip](https://raw.githubusercontent.com/matayuuu/Microsoft-Foundry-Agent-Service-Handson/main/assets/skills/travel-estimation.zip) | 見積もり・日当照会（[SKILL.md](../data/skills/travel-estimation/SKILL.md)） |
   | [preapproval-simulation.zip](https://raw.githubusercontent.com/matayuuu/Microsoft-Foundry-Agent-Service-Handson/main/assets/skills/preapproval-simulation.zip) | 事前承認シミュレーション（[SKILL.md](../data/skills/preapproval-simulation/SKILL.md)） |

3. 3 つの既存ツールと **Tool search: On** を維持したまま **Save** を押します。
4. バージョンメニューで Skills 入りの新バージョン（例：`v2`）を選び、**Set as default（既定値として設定）** を押します。
   **Default（既定値）** が付いた番号を控えます。Lab 8 の Notebook もこのバージョンを使います。

![新バージョンの v2 に「既定値」が付き、古い v1 は別バージョンとして残る](../docs/images/lab07-toolbox-set-default.png)

- 参考 : [Toolbox に Skills を追加する（Preview）](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/toolbox#attach-skills-to-a-toolbox)

## 2. ハーネス付きの Prompt Agent を新規作成する

1. **Build > Agents > New agent > Build an agent** で、`contoso-travel-copilot-harness` を新規作成します。
   **Text** を選び、**Use the Microsoft Copilot harness** にチェックを入れます。
2. **Deployments** で、Lab 1 の `primary_model_deployment_name`（通常 `gpt-5.6-luna`）を選びます。
   ハーネスの選択肢やモデルが表示されない場合は講師に確認します。
3. **Instructions** に次を入力します。

   ```text
   Contoso の合成データだけを扱い、日本語で回答してください。
   金額は推測せず、Web やシェルで代用しません。実際の予約・承認は行いません。
   ```

4. **Tools > Add > Browse toolboxes（ツールボックスを参照する）** から
   `contoso-travel-toolbox` を選び、**Attach** を押します。Agent 側の **Add skills** は使いません。
5. Toolbox の **Actions > Switch version（バージョンの切り替え）** で Skills 入りの番号を確認します。
   別の番号が選ばれていたら切り替え、**Save and start new chat** を押します。

6. [Agent の権限設定](../instructor/runbook.md#lab-7-の権限設定)に従い、新しい Agent の ID
   （`instance_identity.principal_id`）に、この **Foundry プロジェクト**内の **Foundry User** を割り当てます。
   Lab 1 では付与されません。割り当て権限がなければ講師に依頼し、設定が済んでから見積もりを実行します。

## 3. 1 回の質問で Skill の選択を確認する

> [!WARNING]
> モデルとツールの利用には料金が発生します。応答を待たずに再送しないでください。

**Playground > New chat** で、次のメッセージを 1 回送ります。

```text
2027年1月18日出発で、東京からニューヨークへ1人で出張します。ビジネスクラス利用で、帰着日は1月22日と23日のどちらかです。予算は75万円です。航空券・宿泊・日当の内訳と合計を日程ごとに比較して、予算内に収まる方を教えてください。今回は見積もりだけでお願いします。
```

## 完了チェック

- Skills 入りの Toolbox バージョンが既定になっており、新しい Agent もその番号を参照している
- 1 月 22 日帰着の **750,000 円**だけが予算内で、23 日帰着の **781,000 円**は予算を超えている
- **Traces** または下の手順で、Agent が `travel-estimation` を読み込んでから
  2 案の `createTripEstimate` を実行し、`createPreapproval` は呼んでいないことを確認できる

<details>
<summary>講師用：Traces に子スパンが表示されない場合</summary>

Foundry の **Project endpoint**、Agent 名、**Copy message** で取得した `caresp_...` の ID を
それぞれ `PROJECT_ENDPOINT`、`AGENT_NAME`、`RESPONSE_ID` に設定します。
この操作は既存の応答を取得するだけで、推論を再実行しません。

```bash
az rest --method GET \
  --url "${PROJECT_ENDPOINT%/}/agents/${AGENT_NAME}/endpoint/protocols/openai/responses/${RESPONSE_ID}?api-version=v1" \
  --resource https://ai.azure.com \
  --query 'output[?type==`function_call` || type==`mcp_call`].{type:type,name:name,status:status,arguments:arguments}'
```

`function_call` の `skill` の引数で `travel-estimation` を確認します。その後の見積もりの
`mcp_call` は、呼び出し名または `call_tool` の引数に `createTripEstimate` が含まれます。
Skill の読み込みと、帰着日が `2027-01-22`、`2027-01-23` の見積もりがすべて
`completed` であることを確認します。

</details>

Japan East / `gpt-5.6-luna` で、ZIP からの登録と、Skill を指定しない 1 回の質問での
読み込み・見積もりを確認済みです（2026-12-15）。

## 次の Lab

[Lab 8 — Agent Framework で Agent と Harness Agent を作る](08-agent-framework-harness.md)
