# Lab 3 — Foundry IQ（25分）

## ゴール

Lab 2 では、Azure AI Search tool を使って、利用条件をまとめた 1 つの index を
直接検索しました。この Lab では **Foundry IQ knowledge base** を作成し、次の 2 つの
index を検索先（source）として登録します。

- 利用条件をまとめた `contoso-travel-policy`
- 承認手続きをまとめた `contoso-travel-approval`

Foundry IQ は質問を分解し、複数の source から必要な根拠を検索します。たとえば、
「ビジネスクラスに乗れるか」と「誰にどの順番で承認してもらうか」が別の規程に
書かれていても、両方を参照できます。この仕組みを Prompt Agent に接続し、Lab 2 と
同じ質問を送って、Direct search より**回答の根拠が増えること**を確認します。

ここで作る `contoso-travel-knowledge-lab` は、Lab 7 の plain / Harness Agent と Lab 8 の Hosted
workflow からも参照する共通の remote knowledge base です。

> [!WARNING]
> 検索とモデルの呼び出しには料金が発生します。教材の合成データと質問例を使います。

## 1. Foundry IQ knowledge base を作成する

Agent に接続する前に、**Build > Knowledge** で knowledge base を作成します。

1. 左 navigation の **Build > Knowledge** を開きます。
2. **Create a knowledge base（ナレッジ ベースの作成）** を選択し、作成画面の **Foundry IQ resource** で
   `contoso-travel-search` を選択します。先に **Connection** がある画面では、
   そこで `contoso-travel-search` を選んでから作成画面を開きます。

![新ポータルの Foundry IQ で「ナレッジ ベースの作成」を選ぶ](../docs/images/lab03-knowledge-home.png)

3. Lab 1 のデプロイの **Outputs > resourceOutputs** で
   `evaluation_model_deployment_name.value` を確認します。
4. **Basic configuration** の **Name** に `contoso-travel-knowledge-lab` を入力します。
   モデルと推論レベルが見当たらない場合は、**取得品質の向上**を展開します。

   | 項目 | 値 |
   |---|---|
   | Chat completions model | **Deployments** から `evaluation_model_deployment_name.value`（通常 `gpt-5.5`）を選択 |
   | Retrieval reasoning effort | 初期値の **Minimal** から **Medium** に変更 |
   | Output mode | **Extractive data** |

   ![「取得品質の向上」のモデルに gpt-5.5、取得の推論作業に「中」を設定した例](../docs/images/lab03-knowledge-base.png)

   作成画面に **Extractive data** とだけ表示される場合は、そのまま進みます。
   **Description** と **Retrieval instructions** は空のままで構いません。

5. **Knowledge sources (Foundry IQ) > Add sources > Azure AI Search Index** を選択します。

6. ダイアログを次のように設定し、**Create** を選択します。

   | 項目 | 値 |
   |---|---|
   | Name | `travel-rules-source-lab` |
   | Description | `出張の利用条件、フライト・宿泊・日当・領収書などの規程。承認手続きは別の source を参照する。` |
   | Select search index | `contoso-travel-policy` |

   ![登録後の設定例：travel-rules-source-lab の検索インデックスは contoso-travel-policy](../docs/images/lab03-knowledge-source.png)

7. もう一度 **Add sources > Azure AI Search Index** を選び、次を追加します。

   | 項目 | 値 |
   |---|---|
   | Name | `approval-workflow-source-lab` |
   | Description | `事前承認の申請機能、承認者と順序、標準処理日数を確認するための規程。` |
   | Select search index | `contoso-travel-approval` |


8. 2 つの source が一覧にあることを確認して、**Save knowledge base** を選択します。
9. 一覧で `contoso-travel-knowledge-lab` の Status が **Active** になるまで待ちます。

![travel-rules-source-lab と approval-workflow-source-lab の状態が両方「アクティブ」になった例](../docs/images/lab03-save-knowledge-base.png)


## 2. Knowledge base を agent に接続する

1. **Build > Agents > contoso-travel-assistant** に戻ります。
2. 比較条件を揃えるため、**Tools** の **Azure AI Search** で
   **Actions > Remove** を選び、**Save** します。**Remove** が無効で、Azure AI Search が
   Lab 2 の Agent 専用 Toolbox に入っている場合は、その Toolbox の **Actions > Opt out** で
   ツールを直接接続する表示に切り替えてから、Azure AI Search を外します。

![Azure AI Search のアクションから「削除」を選び、Agent から直接検索の tool だけを外す](../docs/images/lab03-remove-direct-search.png)

Search service や index を削除する操作ではありません。接続方法だけを切り替えます。

3. **Knowledge** の一覧から `contoso-travel-knowledge-lab` を開きます。
4. **Use in an agent > contoso-travel-assistant** を選択します。
5. Agent 画面の **Knowledge** に knowledge base が表示されることを確認します。
   **Tools** に直接接続した **Azure AI Search** が残っていないことも確認します。
   この操作で自動保存される場合があります。**Save** が有効なら押し、無効ならそのまま次へ進みます。

## 3. Agentic retrieval を確認する

Playground で **New chat** を選び、Lab 2 と同じ質問を送ります。Direct search の回答が
会話履歴から混入しないよう、必ず新しい会話で比較してください。

```text
片道12時間の国際線を出発2日前にビジネスクラスで予約したいです。
直前予約として添付が必要なもの、ビジネスクラスの承認者と順序、
申請に使う機能名、申請から承認完了までの標準最大営業日数をまとめてください。
```

回答の 4 項目を、次の根拠文書と照合します。引用リンクが表示されない場合の確認方法は手順 4 を参照してください。

| 確認項目 | 根拠文書 |
|---|---|
| 直前予約で添付するもの | [フライト規程](../data/policies/02-flights.md) |
| 承認者と順序 | [承認プロセス規程](../data/policies/09-approval-process.md) |
| 申請に使う機能 | [承認プロセス規程](../data/policies/09-approval-process.md) |
| 標準最大所要期間 | [承認プロセス規程](../data/policies/09-approval-process.md) |

## 4. 回答の根拠を確認する

回答にフライト規程と承認プロセス規程の引用が表示されているかを記録します。
Search index 型の Foundry IQ では、`mcp://searchindex/...` や内部の引用記号のまま表示されることがあります。
通常の Web リンクとして開けなくても、次の手順で取得した根拠を確認できます。

1. Playground の回答下部にある **Traces** を開きます。回答にボタンがなければ Agent の
   **Traces** から送信した時刻に対応する会話を開きます。
2. **Trajectories** の検索欄で `knowledge_base_retrieve` を検索し、
   該当する処理の **Input + Output** を開きます。
3. **Input** の質問と、**Output** に含まれる `flights` / `approval_process` の文書を確認します。
   上の表を使って、取得した文書で裏付けられる正しい回答を数え、Lab 2 で記録した結果と比較します。
   引用リンクが表示されなかった場合は、文書取得の成否とは別に記録します。

## 完了チェック

- 4 項目すべてが正しく、取得した根拠で裏付けられる回答が Direct search より増えている
- `knowledge_base_retrieve` の出力に `flights` と `approval_process` の文書がある
- 回答の引用リンクが表示されたかを記録している。内部記号のままなら表示上の問題として残す

<details>
<summary>回答後の確認ポイント</summary>

比較用質問は次の 4 項目を確認します。

| 確認項目 | 規程に基づく内容 |
|---|---|
| 直前予約で添付するもの | Contoso Expense にマネージャーの承認コメントを添付 |
| 承認者と順序 | マネージャー、次に部門 VP |
| 申請に使う機能 | `事前承認リクエスト` |
| 標準最大所要期間 | 4 営業日 |

目安は Direct search が 1/4、Foundry IQ が 4/4 です。回答文に値が書かれていても、
対応する根拠文書が取得できていなければ、裏付けのある回答には数えません。

</details>

背景仕様は
[What is Foundry IQ?](https://learn.microsoft.com/azure/foundry/agents/concepts/what-is-foundry-iq)、
[Connect Agents to Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/foundry-iq-connect)、
[Retrieval reasoning effort](https://learn.microsoft.com/azure/search/agentic-retrieval-how-to-set-retrieval-reasoning-effort)、
[MCP の応答形式](https://learn.microsoft.com/azure/search/agentic-retrieval-how-to-retrieve#review-the-mcp-response)
を参照してください。

## 次の Lab

[Lab 4 — Travel Ops API の Toolbox](04-tools-toolbox.md)
