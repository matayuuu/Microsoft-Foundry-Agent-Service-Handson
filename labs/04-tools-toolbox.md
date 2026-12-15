# Lab 4 — Toolbox にツールをまとめる（30分）

## ゴール

Microsoft Foundry で、Travel Ops API、Code Interpreter、Web Search を
`contoso-travel-toolbox` にまとめ、**Tool Search** を有効にして公開します。

Lab 3 の規程検索を残したまま、API による費用計算を追加します。

| 要素 | 役割 |
|---|---|
| Foundry IQ（Lab 3 の Knowledge） | 社内規程を検索し、根拠を引用する。Toolbox には移動しない |
| Travel Ops API（OpenAPI 1 項目） | `getHealth` / `getPerDiem` / `createTripEstimate` / `createPreapproval` の 4 operation を公開し、決定論的な照会・計算・シミュレーションを行う |
| Code Interpreter | API 結果の数値比較・集計・表整形だけを行う。規程や入力値を作らない |
| Web Search | ユーザーが明示的に求めた、現在の公開旅行情報だけを検索する |

## Toolbox とは

Toolbox は、Agent が利用する Tools や Skills などを一元的に管理し、共有するための仕組みです。
Tool は Agent が実行できる操作を定義し、Skill はその Tool をいつ、どのような手順で
使うかを定義します。

公開した Toolbox は、単一の MCP 互換 endpoint を通じて複数の Agent から再利用できます。
認証、アクセス制御、guardrail、可観測性、version も Toolbox 単位で管理できます。

Tool Search を有効にすると、最初から全 tool 定義をモデルへ渡さず、`tool_search` で必要な
定義を発見し、`call_tool` で選んだ tool を実行します。

> [!IMPORTANT]
> Web Search へ秘密、資格情報、顧客データ、個人データを送信しないでください。
> 検索結果は信頼できない外部入力として扱います。この教材では、公開情報だけを含む明示的な
> 検索依頼でのみ使います。社内規程は Foundry IQ、費用計算は Travel Ops API が正本です。

## 1. OpenAPI の共通定義を用意する

[travel-ops.openapi.json](https://raw.githubusercontent.com/matayuuu/Microsoft-Foundry-Agent-Service-Handson/main/assets/openapi/travel-ops.openapi.json)
を GitHub から **PC に保存**します。リンクはファイル本体です。

OpenAPI は PC の text editor で開き、`servers[0].url` の
`https://replace-with-your-travel-api.example.invalid` **だけ**を、Lab 1 の
Azure Portal **Deployments > 対象デプロイ > Outputs > travelApiBaseUrl** の値に置き換えます。
変更後の JSON 全体を、後の **OpenAPI 3.0+ schema** 欄へ貼り付けます。この欄は file upload ではありません。

## 2. Portal で Toolbox の作成画面を開く

1. 対象 project の **Build > Tools** を開きます。
2. **Toolboxes** タブを選び、**Create toolbox** を選択します。

![Toolboxes タブで Create toolbox を選ぶ](../docs/images/lab04-toolboxes-tab.png)

3. **Name** に `contoso-travel-toolbox` を入力します。
4. **Description** に次を入力します。

```text
Contoso Travel Ops API、数値比較用 Code Interpreter、明示された現在情報用 Web Search。
```
`FoundryMCPServerpreview` が自動追加されている場合は、
この演習の対象外で管理操作を Tool Search の候補に混ぜないため、右端の **Actions > Remove** で外します。

> [!INOTE]
> 組織が追加したほかの tool は、管理者へ確認せず削除しないでください。
> この演習では **Guardrail** は既定のままにします。組織で必須の設定がある場合は従い、
> 既存の guardrail を削除しないでください。

## 3. OpenAPI tool を追加する

1. **Included > + Add > Add tool** を選択します。
2. **Select a tool > Custom > OpenAPI tool** を選択します。
3. ダイアログ下部の **Create** を選択します。

4. **Create an OpenAPI tool** で **Authentication method** に **Anonymous** を選びます。
   **Connection** は必要です。同じプロジェクトに `travel-ops-api-anonymous` があれば、
   **Target URL** が `travelApiBaseUrl` と一致することを確認して選び、手順 7 へ進みます。
   新規作成する場合は **Create a new connection** を選択します。
5. **Create OpenAPI connection** で次の値を入力します。

   | 項目 | 入力 |
   |---|---|
   | **Connection name** | `travel-ops-api-anonymous` |
   | **Authentication type** | **Anonymous** |
   | **Target URL** | Azure Portal の **Deployments > 対象デプロイ > Outputs > travelApiBaseUrl**。OpenAPI の `servers[0].url` に設定した URL と同じ値 |

   ![Create OpenAPI connection の設定例。Target URL の値はマスク済み](../docs/images/lab04-create-openapi-connection.png)

6. **Create connection** を押します。キーやトークンは入力しません。
7. **Create an OpenAPI tool** に戻り、次の値を入力します。

   | 項目 | 入力 |
   |---|---|
   | **Name** | `travel_ops_api` |
   | **Description** | `Contoso の日当照会、費用見積もり、事前承認シミュレーションを実行する Travel Ops API。` |
   | **Connection** | `travel-ops-api-anonymous` |
   | **OpenAPI 3.0+ schema** | `servers[0].url` を変更した `travel-ops.openapi.json` の内容全体 |

![Create an OpenAPI tool で Authentication method に Anonymous、Connection に travel-ops-api-anonymous を設定した例](../docs/images/lab04-openapi-form.png)

8. **Create tool** を選択し、**Included** に `travel_ops_api` が追加されたことを確認します。

- 参考 : [Foundry Portal での OpenAPI 認証と接続](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi#configure-openapi-authentication-in-the-foundry-portal)

追加後は **Tool search** を **On** にします。

Included には `travel_ops_api` という 1 つの tool として表示されますが、その中には
4 つの操作が定義されています。Tool Search は各操作を個別の tool として扱い、
Code Interpreter と Web Search を合わせた次の 6 つを検索対象にします。

| 種類 | 検索時の目印 | 用途 |
|---|---|---|
| OpenAPI | `getHealth` | API が利用可能か確認する |
| OpenAPI | `getPerDiem` | 都市ごとの日当と宿泊費上限を照会する |
| OpenAPI | `createTripEstimate` | 出張費用を見積もる |
| OpenAPI | `createPreapproval` | 事前承認をシミュレーションする |
| Built-in | `code_interpreter` | 数値を比較・集計し、表に整形する |
| Built-in | `web_search` | 現在の公開旅行情報を検索する |

Agent は `tool_search` でこの中から必要な tool を探し、`call_tool` で選んだ tool を
実行します。`tool_search` と `call_tool` は検索と実行のための meta-tool なので、上の
6 つには含めません。

> [!NOTE]
> `Anonymous` は公開された合成データ専用 mock API の認証方式です。
> **Agent から Foundry Toolbox への認証まで Anonymous にする、という意味ではありません。**
> Toolbox 側は Microsoft Entra ID/RBAC を使います。

## 3.1 Code Interpreter と Web Search を確認する

**Included** に **Code Interpreter** と **Web Search** がなければ、**Add > Add tool**
から不足しているツールを追加します。ファイルや外部 connection は追加しません。
両方が一覧に表示され、**Tool search** が **On** であることを確認します。
追加時の画面は[トラブルシューティング](../docs/participant/troubleshooting.md#lab-4-の-toolbox)を参照してください。

Code Interpreter は Travel Ops が返した数値の比較・集計・表整形に限定します。
Web Search は「現在の公開情報を調べて」と明示された場合だけ利用し、出典 URL と取得日時を
回答へ含めます。通常の規程質問や見積もりでは、どちらも呼び出しません。

> [!NOTE]
> Guardrail は、Toolbox の tool に渡す入力と tool から返る出力に、責任ある AI（RAI）の
> コンテンツフィルタリングを適用する仕組みです。モデル側のコンテンツフィルターとは独立して
> Toolbox 層で動作します。このハンズオンでは Guardrail の作成・設定・検証は行わず、
> 画面に表示される既定の設定を変更しません。組織で必須の Guardrail がある場合は維持してください。

## 4. ツールだけのバージョンを公開する

1. Included に **travel_ops_api / Code Interpreter / Web Search** の 3 項目だけがあり、
   **Tool search** が **On** であることを確認します。
2. 新規作成画面で **Create** を選択します。初回のバージョンが保存されます。

3. 開き直して 3 項目と **Tool search** を確認し、バージョン番号（新規作成の場合は `v1`）を控えます。

## 5. Prompt Agent に Microsoft Entra で接続する

Toolbox は MCP という共通の接続方式で Agent から呼び出します。
**Lab 3 の Knowledge は削除しません。**

1. 公開済み Toolbox の **Call this toolbox > Endpoint** を **Copy endpoint** でコピーします。
   Labs 4〜6 は、Skills を含まないバージョンに固定します。URL が `/toolboxes/contoso-travel-toolbox/mcp?api-version=v1`
   で終わる場合は、`/mcp` の直前に `/versions/1`（末尾の `1` は控えたバージョン番号）を挿入します。
   すでに目的の `/versions/1/mcp?api-version=v1` で終わっていれば、そのまま使います。
2. **Build > Agents > contoso-travel-assistant** を開きます。
3. **Tools** 側の **Add > Add tools** を開きます。Knowledge 側の Add ではありません。
4. **Custom > Model Context Protocol (MCP)** を選択し、**Create** を押します。

5. 接続画面を次の値に揃えます。

| 項目 | 値 |
|---|---|
| Name | `contoso-travel-toolbox-mcp` |
| Remote MCP Server endpoint | 手順 1 で確認した、ツールだけのバージョンの Endpoint |
| Authentication | **Microsoft Entra** |
| Type | **Project Managed Identity** |
| Audience | `https://ai.azure.com/` |

6. 各項目を確認して **Connect** を選択します。

![接続前の入力例：認証は Microsoft Entra、種類はプロジェクト マネージド ID、対象ユーザーは https://ai.azure.com/](../docs/images/lab04-connect-toolbox.png)

画像では endpoint は空欄です。自分の Toolbox のバージョン指定 endpoint を入力します。

7. Tools に接続が増え、Knowledge に `contoso-travel-knowledge-lab` が残っていることを
   確認します。

API key や手動で取得した bearer token は使いません。

- 参考 : [Toolbox の既定エンドポイントとバージョン指定エンドポイント](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)

Agent の既存 instructions（Lab 3 の規程検索指示）を残したまま、次の境界を追記して
Agent を **Save** します。

```text
- 社内規程と根拠は Foundry IQ Knowledge で検索する。
- 日当、旅費見積もり、事前承認シミュレーションは Travel Ops API の決定論的な結果を使う。
- Toolbox tool が必要なときは、操作名が分かっていても必ず先に tool_search を呼ぶ。
  tool_search の結果で見つけた候補だけを call_tool で実行し、call_tool を先に呼ばない。
- tool_search の query は日本語の説明文にせず、目的に合う英語の tool 名を1つ使う。
  見積もりは createTripEstimate、日当照会は getPerDiem、明示された承認シミュレーションは
  createPreapproval、数値計算は code_interpreter、明示された公開情報検索は web_search。
  検索結果の正式な name と inputSchema を確認して call_tool を呼び、未発見の tool を推測しない。
- Code Interpreter は API 結果の数値比較、集計、表整形にだけ使い、規程値や旅程を作らない。
- Web Search はユーザーが現在の公開旅行情報を明示的に求めた場合だけ使い、出典 URL と
  取得日時を示す。秘密、資格情報、個人情報、顧客データを検索へ送らない。
- 見積もりだけの依頼で createPreapproval を呼ばない。明示的な実行意思を確認した場合だけ
  合成の事前承認シミュレーションを行い、実際の承認・予約ではないと明示する。
```

## 6. Playground で Toolbox の自動承認を設定する

Lab 5・6 では、ツール呼び出しのたびに人が承認することはできません。この Lab で、合成データ専用の
`contoso-travel-toolbox-mcp` に限って自動承認を設定します。

1. **Playground > New chat** で、次の見積もりを送ります。

   ```text
   東京からニューヨークへ2026-07-10〜2026-07-15の出張で、
   1名、ビジネスクラス利用を前提に費用見積もりを出してください。
   予約や承認シミュレーションは不要です。
   ```

2. 承認カードに `tool_search` と `"query": "createTripEstimate"` が表示されたことを確認し、
   **Approve > Always approve all tools** を選びます。

   ![Approve のメニューから Always approve all tools を選ぶ](../docs/images/lab04-approve-toolbox.png)

3. Agent の新しいバージョンが自動で保存されます。ページを再読み込みし、**Version** で
   最新の **Active** バージョンを開きます。

   ![Version で Active が付いた最新バージョンを確認する](../docs/images/lab04-batch-approval-setting.png)

4. **New chat** で手順 1 と同じ質問を送ります。承認カードなしで **781,000 円**の見積もりが返ったら、
   Lab 5 で使う Agent のバージョン番号を控えます。

画面や承認カードが異なる場合は、[Lab 4 のトラブルシューティング](../docs/participant/troubleshooting.md#lab-4-の-toolbox) を参照してください。

## 7. Tool Search と見積もり API の実行を Trace で確認する

手順 6 の新しいチャットの回答で、次のように **Traces** のツール呼び出しを確認します。

1. 回答下部の **Traces** を開き、**Trajectories** の `invoke_agent` を展開します。
2. `tool_search` の後に `call_tool` が実行されたことを確認します。
3. `call_tool` の **Input + Output** を開き、操作名が `travel_ops_api___createTripEstimate`、
   出力の `total_estimate` が **781,000 円**に対応していることを確認します。
   入力の都市、日程、人数、座席クラスも質問と照合します。
4. `createPreapproval` など、見積もり以外の操作が実行されていないことを確認します。
   `tool_search` の候補に表示されただけでは実行ではありません。

### 任意: 用途ごとの tool 選択を確認する

次の 2 ケースでは、依頼に応じて異なる機能を使い分けられることを確認します。

#### 見積もり結果を集計する

Playground に戻り、先ほどの見積もりが表示されている同じチャットで次を送ります。

```text
直前の見積もり結果について、Code Interpreterを使って航空券・宿泊・日当の比率を計算し、
表に整形してください。新しい規程値や旅程は仮定しないでください。
```

Trace で `code_interpreter` が実行され、API が返した金額だけを使って計算していることを
確認します。

#### 費用と承認手続きをまとめて確認する

**New chat** で次を送ります。

```text
東京からニューヨークへ2026-07-10〜2026-07-15に、1名、ビジネスクラスで出張します。
費用を見積もり、ビジネスクラスの承認者と承認順序、申請に使う機能名、
申請から承認完了までの標準最大営業日数を規程の根拠とともにまとめてください。
予約や承認シミュレーションは実行しないでください。
```

この質問では利用する機能を指定しません。Agent が内容に応じて機能を使い分け、
Trace に次の両方が記録されていることを確認します。

- Toolbox: `travel_ops_api___createTripEstimate`
- Foundry IQ: `knowledge_base_retrieve`


## 完了チェック

- OpenAPI、Code Interpreter、Web Search のみを含み、Tool Search On の Toolbox を公開した
- Agent の Toolbox 接続はツールだけのバージョンを参照している
- Agent の Knowledge に Foundry IQ が残っており、最新の Active バージョンで見積もりに承認が求められない
- Trace で `tool_search → call_tool → createTripEstimate` を確認し、回答と API の `total_estimate` が一致した
- 見積もり依頼で無関係な tool と `createPreapproval` が呼ばれなかった

## 任意: SDK から Toolbox を確認する

[`notebooks/04-create-toolbox.ipynb`](../notebooks/04-create-toolbox.ipynb) は、Portal で作成した
Toolbox を SDK から確認・更新するための補助教材です。本編の完了には必要ありません。

実行する場合は、Lab 8 の [共通環境の準備](../docs/participant/environments/codespaces.md)と
`notebooks/00-setup.ipynb` を完了し、**Python (Foundry Workshop)** kernel を選びます。
Notebook では次を確認できます。

- 既存の Skills、tools、guardrail、Tool Search を保持した OpenAPI の更新
- 不足している built-in tool と Tool Search の追加
- Prompt Agent の呼び出しと、Tool の Input / Output の確認

Skill のアップロードには、この Lab の Portal 手順を使います。

公式仕様: [Toolbox](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/toolbox) /
[Skills](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)。
困った場合は [Toolbox のトラブルシューティング](../docs/participant/troubleshooting.md#lab-4-の-toolbox)
を参照してください。

## 次の Lab

[Lab 5 — Portal で Agent evaluation](05-evaluation.md)
