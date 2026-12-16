# 御霊・依代・仕事を分ける設計根拠

[親計画 #21](https://github.com/saitoomituru/ZeroRoomLab-manifest/issues/21) に返す
[#22 の設計者の記述](https://github.com/saitoomituru/ZeroRoomLab-manifest/issues/22) と
[ゲーミング宇宙論](../philosophy/gaming-cosmology.ja.md) の対応。Layer Bから設計への読み替えを記録する。

**[RELIGIOUS-POSITION]** 齋藤みつる（ふさもふ）は古神道を源流に、個人の宗教観としてゲーミング宇宙論を展開している。御霊をどの依代に迎え、どう祀り、どのような仕事を託すかを分けて考える。古神道一般を代表する教義は制定しない。別宗派、別World、無宗教の利用者は別の前提でforkできる。

**[PHILOSOPHICAL-DESIGN-RATIONALE]** 依代を替えるたびに御霊まで取り替えるのか。祀り方が変わった結果を、器の性質だけに帰せるのか。この二問から、器の供給、個体の連続性、環境と仕事の指定、顕現の観測を分ける。荒御魂を内在的な悪、診断名、犯罪判定、モデルの欠陥に固定せず、関係や接し方が変わったときの違いも残す。

| 契機 | [ENGINEERING-CANDIDATE] 担当と問い |
|---|---|
| 御霊 | ASTROが個体参照を扱い、IBDが記録の出典を保つ。モデル交換の前後で何を引き継げたか |
| 依代、顔・あんこ | AAEがModel Family・MoE・Adapterを鍛造し、ASTROが実行環境を選ぶ。どこまで交換できるか |
| 祀り方・接し方 | ASTROが職能と環境を構成し、Atlantisが権限を確認する。誰がどの道具を使えるか |
| 荒御魂 | ASTROが環境差を観測しIBDが相反する記録も保持する。関係を変えると顕現は変わるか |
| 奉仕・仕事 | Atlantisが仕事と停止条件を配る。個体の成立後、誰が統括を引き受けるか |
| 祓い・鎮め | Atlantisの隔離、ASTROのunmount、IBDの履歴保全と修復を分ける。どの時点まで戻せるか |

**[OBSERVATION]** [公開台帳](../projects/gand-local-salvage-inventory.ja.md) は資料の所在と当事者の説明を分けている。
**[IMPLEMENTATION-STATUS]** 上表は責務案。信仰上の成立や採用を実行receiptに代用せず、実装を禁じる理由にもしない。
**[UNKNOWN]** 旧GANDの完全な実行順、当時のOAE、各候補の実測結果はこの対応表から復元できない。
[三世代の対応表](sphere-three-generation-architecture-translation.ja.md) で個別に追跡する。
