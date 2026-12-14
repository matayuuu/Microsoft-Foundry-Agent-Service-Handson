# Lab 6 — Agent Optimizer（20分）

## ゴール

Lab 5 の 7 問で広く評価した Prompt Agent を出発点に、**見積もりと事前承認の案内を一度に返せるか**に
絞って指示文を改善します。候補の生成と前後の比較には Lab 6 専用の同じ 4 問を使います。
Lab 5 の点数とは比べません。

> [!WARNING]
> 最適化ではモデルとツールを繰り返し呼び出すため、料金が発生します。

## 1. 最適化の対象を設定する

1. **Build > Agents > contoso-travel-assistant** を開きます。Lab 5 で評価したバージョンが
   比較元（**baseline**）です。
2. **Playground > Optimize > Choose a goal > Improve quality** を選びます。
3. Lab 1 の **Outputs > resourceOutputs** でモデル名を確認し、**Target** を設定して **Next** を押します。

   | 項目 | 値 |
   |---|---|
   | **Version** | Lab 5 で評価したバージョン |
   | **Choose targets** | **Instruction** のみ |
   | **Optimization model** | `optimizer_model_deployment_name.value`（`gpt-5.5`） |
   | **Max candidates** | `1` |
   | **Evaluation model** | `evaluation_model_deployment_name.value`（`gpt-5.5`） |

![最適化の対象バージョン、モデル、候補数を設定する](../docs/images/lab06-target-settings.png)

## 2. 4 問の Dataset を登録する

1. [lab06-optimizer-training.jsonl](../data/eval/lab06-optimizer-training.jsonl) を PC に保存します。
2. **Data > Select dataset and criteria > Upload dataset** を選びます。

![Select dataset and criteria に切り替える](../docs/images/lab06-existing-data.png)

3. **New dataset name** に次の名前を貼り付けます。

   ```text
   contoso-travel-lab06-training
   ```

4. **Choose file** で保存した JSONL を選び、**Upload** を押します。
5. 一覧で `contoso-travel-lab06-training` の今回登録したバージョンを選び、**Next** を押します。

## 3. 評価器を選んで実行する

1. **Criteria** では [Contoso Travel Rubric](../docs/participant/contoso-travel-rubric.md) だけを選びます。
   **Threshold** を `0.6` にして **Apply > Next** を押します。

![Optimizer の custom rubric 選択](../docs/images/lab06-optimizer-criteria.png)

2. **Review** でバージョン、dataset、評価器と **Estimated cost** を確認し、**Submit** を 1 回押します。
3. Agent の **Optimize** タブで今回の実行を開き、**Succeeded** になるまで待ちます。

## 4. 同じ 4 問の結果を比べる

1. **Candidate results > View changes** で指示文の差分を読みます。
2. **Evaluations** で今回の実行に対応する `agent_optimization_eval_opt_…` を開きます。
   `baseline` を開き、**query** を確認します。
3. `candidate_1` と、**同じ Target の `minibatch_…`** の採点結果を合わせて確認します。
   baseline と同じ 4 問が揃ったら、**Candidate results** の総合点を比べます。
4. 見積もりと規程照会を含む 1 問を選び、**View details** と会話の Trace で、採点理由とツールの
   実行を確認します。

## 完了チェック

- baseline と候補を同じ 4 問で比較し、指示文の変更と結果の差を説明できる
- **Promote candidate** は押さず、配信先は baseline のままにする

点数が上がらなくても、同じ条件で比較できれば完了です。
手順で詰まったときは [Lab 6 のトラブルシューティング](../docs/participant/troubleshooting.md#lab-6-の最適化) を参照してください。

- 参考 : [Quickstart: Optimize a prompt agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-optimize-prompt-agent)

## 次の Lab

[Lab 7 — Agent Framework で Agent と Harness Agent を作る](07-agent-framework-harness.md)
