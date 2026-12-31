# 第2回 解答

## 演習

- 使ったモデル・設定（`result.json` の `config` から）： 
"config": {
    "base_model": "Qwen/Qwen3.5-0.8B",
    "revision": "2fc06364715b967f1860aea9cf38778875588b17",
    "seed": 42,
    "num_train_epochs": 20,
    "warmup_steps": 6,
    "lr": 0.0002,
    "lora_r": 16,
    "lora_alpha": 32,
    "max_seq_len": 512,
    "max_new_tokens": 96,
    "gen": {
      "do_sample": false
    }
- 自分で学習を実行したか（`executed_training_myself`）：はい
- 学習前：`format_rate` =0.09523809523809523　 / `content_rate` =　 0.0
- 学習後：`format_rate` =1.0　 / `content_rate` =0.9047619047619048　
- 退行した質問：[]
- 学習後に残った失敗と、その型（根拠なしの質問に断定した / 根拠ありの質問に確認要求で逃げた / 形式の崩れ）：

成績はいつ出ますか:{"answer": "提出期限は 9 月 30 日 23:59（日本時間）です。", "needs_review": false}   根拠なしの質問に断定した
オフィスアワーは事前予約が必要ですか:{"answer": "質問は毎週火曜 17:00〜18:00 のオフィスアワーで受け付けます。", "needs_review": false}  根拠ありの質問に確認要求で逃げた

- 知識を問う質問（セクション 6）の結果（学習前の分類 → 学習後の分類）と気づいたこと：

この講座の最終課題の締切はいつですか:format_error→asserted
担当教員の名前は何ですか：format_error→needs_review
次回の講義のテーマは何ですか：format_error→needs_review
課題の提出期限はいつですか：format_error→asserted
学習前は形式違反になりやすく、学習後は「確認が必要」と「断定」の両方が出る

- 学習で変わったこと・変わらなかったこと：
Fine-Tuning では口調を変えるが、知識を吸収するとは断言できない。
## 宿題

- 取り組んだレベル：基礎
- 変えた設定やデータ：lora_r:16→4
- 結果（比較表や数字）：

format_rate　　1→1
content_rate　0.9047619047619048→0.8571428571428571
最終 loss　　　0.014008→0.013119
学習時間　　　230 秒→226 秒

- ファインチューニングが向く場面・向かない場面についての考察：Fine-Tuning では口調を変えるが、知識をあまり吸収しない
