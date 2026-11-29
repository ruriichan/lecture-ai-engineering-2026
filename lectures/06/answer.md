# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
glossary_search_glossary
fetch_fetch
aws_aws___read_documentation
aws_aws___search_documentation
aws_aws___list_regions
aws_aws___get_regional_availability
aws_aws___retrieve_skill
- STEP 2 の [tool call]：
[tool call] glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：
[tool call] fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：
[tool call] aws_aws___search_documentation({'search_phrase': 'Amazon S3 Versioning overview'})
- 気づき・疑問：
今回質問に応じてAIが用語集・Web取得・AWS検索のツールを使い分けていたが、どのように判断するのか。
## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル： 実装 
- やったこと：
MCPを利用して、Word形式の実験記録を検索できるAIを作成した。実験記録を検索するMCPサーバーを作成し、AIエージェントから検索ツールを呼び出せるようにした。また、架空の実験記録を作成して、「OXT抗体の染色条件」について質問し、実験記録から一次抗体の希釈倍率や反応条件、二次抗体の情報を取得できることを確認した。
- 結果：
AIが質問内容に応じて実験記録検索ツールを選択し、Wordファイルに記録された情報を取得して回答できた。MCPを利用することで、AIに自分で作成した検索機能をツールとして接続できることを確認した。
- 気づき・疑問：
MCPを利用すると、AIに必要な機能をツールとして追加できることが分かった。一方で、実験記録の数が増えた場合、同じキーワードを含む記録が大量に見つかり、AIがどの記録を参照すべきか判断しにくくなる可能性があると感じた。記録の日付や実験条件などを利用して検索結果を絞り込んだり、意味の近い記録を検索する仕組みを使ったりすることで、この問題を解決できるのか疑問に思った。
