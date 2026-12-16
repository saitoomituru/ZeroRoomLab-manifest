# Sphere系デプロイユースケース：意味OS・家電・商業ディストリビューション

状態: [REVIEW] [ARCHITECTURE / DEPLOYMENT HYPOTHESIS] [§9.2 MOCK TESTED / RUNTIME NOT TESTED]
日付: 2026-12-10
License: CC-BY-4.0
対象: Portable Civilization #47 / ASTRO・AAE・Atlantis #21
Source: 2026-12-10 Architect Designerとの設計会話と下記公開資料。既存仕様の置換ではなく製品配置・UX・検証のcrosswalk。

## 1. 目的
Fork the Lab. Deploy a World. 個別製品を研究所が独占開発するのではなく、メーカー、個人、商業ディストロが必要な部品だけ組み合わせて製品化できる盤面を供給する。贈与コモンズと下流営利市場を両立する。純正Agency、自作Agency、第三者Agency、AIなしを選ぶ自由を保持する。全製品への全stack搭載や共通ストア加入は要求しない。

## 2. 責務と配置
| Component | 責務 | 非責務 |
|---|---|---|
| AAE | Model/専門MoE/結合adapterの鍛造、推論runtime | Ghost/記憶正本、全Agencyの統括 |
| IBD | 記憶・特徴点・Evidenceの保持と接続 | 全製品の学習方式の指定 |
| Instance Ghost | 個体性・個体別configの参照元 | 基底モデルの演算性能 |
| ASTRO | Model→AGI/Agency成端、二storeのbinding、帰還UX | OS全体のAgency統括 |
| Atlantis | 成端済みAgencyの受理、意味接続・仕事・障害隔離 | ホストkernelの置換、全Agencyの再人格化 |
| MAGI | 独立した三Positionの監査・調整 | 多数決による真理・authority生成 |
| FAM/FQuery/OAE | 意味探索、経路、観測射程、receipt | 個別製品の全品質保証 |
| Fold7G/Trion Bond | 意味・因果・規範の接続と劣化管理の研究対象 | 物理通信の代替を一律要求 |

ASTROの独立性は既存 #21 と ASTRO #7 に従う。すでに成端済みの外部AgencyはAtlantisへ直接受理可能。ここでAGIはArchitect Designerの成端済み汎用Agencyという設計語彙であり、一般的AGI達成の実証claimではない。AAEだけのIoTはASTROやAtlantisを必須としない。直接接続、母艦、router、スマホ、単体ASTROは並行branch。

## 3. エッジ主権・二系統結合・Resolution
```
Instance Ghost <-> 扁桃体MoE（初期整列）
IBD / Personal Vector Memory <-> 海馬MoE（低次元投射weight干渉）
  -> model-specific coupling IF
  -> ASTRO boot / Agency成端
  -> optional Atlantis / Edge MAGI
  -> 高次元専門家MoE・外部LLM・HPC（Resolution）
成端済みprovider Agency -> Atlantis（ASTRO bypass）
```
特徴点数N、embedding次元d、投射次元r、検索件数k、基底model規模Pを独立に扱う。小型整列・干渉モデルだけを鍛造/蒸留し、既存基底・専門家を原則凍結する費用対効果仮説。挿入位置とIFはmodel family/revision別に実験する。閉じたAPIのcontext injection成功を内部weight干渉成功としない。AAE研究炉には小型学習・蒸留・必要な勾配計算・adapter検証設備が必要。日常edge推論設備と分離する。記憶・Ghost・権限・開示範囲・停止条件はedgeで管理し、必要な演算を外部へ委託する。外部結果は候補/receiptであり自動正本化しない。

## 4. WEAVER A/B/C と帰還UX
Macの移行アシスタントを例に、移行失敗でも新ハードの演算性能が維持される場合があるが、ユーザーが「自分のMacが戻ってきた」と認知できなければUX障害としてサポートする価値がある。ASTROのboot同一性は、推論文字列・重み・hashの一致ではなく、自我/Ghost同一性をユーザーが認知するUX指標を主とする。技術的integrityは支援証拠であり、UXそのものではない。

| Bの継続性 | Cの能力 | UX評価候補 |
|---|---|---|
| 維持 | 拡張 | 自分のAgencyが成長した |
| 維持 | 縮退 | 自分のAgencyが低火力で動く |
| 喪失 | 正常/拡張 | 移行/帰還のUX障害候補 |
| UNKNOWN | 任意 | 未評価。正常/死亡を断定しない |

同じGhostを異なるmodelで起動した際、ユーザーの帰還認知、固有文脈、関係性、config継承、違和感、再説明負担を比較する。COSPLAY_MANJU_DRIFT、既存manifestation状態と照合。B/Cの評価は独立し、片側greenを全体greenにしない。これは製品UXの局所crosswalk候補であり、Weaver B=MATCH/C=FITの直接対応を確定しない。G/D/LをA/B/Cに置換しない。形而上学的自我の実在判定でもない。

## 5. 意味OSと障害ドメイン
GNOMEがDebian系以外にも乗るように、Atlantisは交換可能なhost基盤の上の意味実行環境を目指す。DebianはdistributionでLinux kernelそのものではない。POSIX、Linux、macOS、iPadOS等のhost/bridge能力は個別検証。Aの障害はkernel、daemon、transport、device等の下位原因候補へ切り分ける。通信断だけでGhost死亡とはしない。
Fold7G Trion Bond原資料のSelf-State / Causal Trace / Normative Stateを保持し、Agency nodeとbond edgeそれぞれの接続劣化、観測不能、局所障害、再接続、隔離を管理する。A正常でもB劣化はあり、C正常でも意味的に死んだと認知される場合がある。OSが一Agencyの障害で飛ばないこと、逆にOS障害でAgencyのidentity/storeを破壊しないことが意味OSの責務。意味的死亡はscope付き観測/UX/契約状態であって普遍的存在判決ではない。ASTROとAtlantisは独立した修復単位。既存Trion protocolを上書きせず、劣化状態・閾値・receiptは実験候補。

## 6. デプロイ配置例
| Use case | Device側 | 母艦/外部 | 価値 |
|---|---|---|---|
| センサー/家電 | AAE由来推論、機器IF | optional Atlantis/router/スマホ | 小型・局所制御 |
| ロトム風家電 | ASTRO、純正/自作Ghost、専門モデル | optional IBD/Atlantis | 買替え時の帰還UX |
| スマホ/iPad | edge MAGI、記憶・権限、必要時ASTRO | 外部Agency/CI/HPC | PCレス主権・開発 |
| 商業ディストロ | 自社SoC最適化Linux、選択component | 自社support/market | 自由な製品化 |
| 研究炉 | AAE学習・蒸留・結合実験 | 許可されたcompute | 交換可能artifact |
| 村/オフグリッド | 選択module・縮退運転 | optional連携 | 通信/電力不足下の継続 |

ロトムは説明上の作品参照のみ。第三者assetや公式提携を主張しない。メーカーは純正Agencyを付けても、専門モデルのみ販売してもよい。ユーザーは個体別configをInstance Ghost単位で管理できることを目標とする。機器固有安全制御・権限は独立。

### 6.1 Solution系列と製品デプロイの対応（2026-12-10 Architect Designer宣言）

| 製品系列（略記） | /2のSolution class | 主な製品配置 |
|---|---|---|
| 0.xxx.n | Developer | SphereDOS・開発/研究環境 |
| 1.xx | Purpose | パーソナル・個人端末 |
| 2.xxx | Shared Reality | SOHO・ホームサーバー・パソコン |
| 3.xxx | World Law | MMOクライアント環境 |
| 4.xxx | Meta-World | データセンター向け |

1〜4の製品配置は今回の当事者宣言、0は既存責務座標からの参照。正式表記は m.xxx.n（UserContextSolution.SDKSeries.ProtocolKernelGeneration）。略記は新しいversion schemaではない。既存の[責務座標](../theory/sphere-context-os-responsibility-coordinate.ja.md)に従い、配置例をContext責務へ投影する。PC上の1/2/3系列共存等を禁止せず、物理hostの種類だけでSolutionを分類しない。3は参加するWorldの法則とクライアント側projection、4は複数World/branch/projection/commitのmeta-orchestrationを主対象とする。DC上の全処理を4に分類する意味ではない。系列は性能順位・価格順位・直列開発順ではなく、同時配置可能。世代namespace、SDK Series、Protocol/Kernel Generation、release/tag、旧/1座標を変更しない。

## 7. 家庭内記憶と洗濯機
衣類の種類・汚れ・家族の洗濯習慣は局所AAE/家庭内IBDで扱い、外部クラウド送信を必須としない。スマホへは洗剤/柔軟剤の残量不足等、必要な通知のみ。外部価格・在庫検索は必要な商品名等だけを許諾範囲で送る。家族の生データを商材の前提にしない。複数人の閲覧/更新/削除権限と漏洩・通信断を別fixtureにする。家電の分類・制御・UI自体はメーカーが独自設計する。家電買替え時も生活文脈の継続を試験する。

## 8. 調理機器とLAST_ORDER
架空fixture: ピザ専門Agencyが380℃を要求し、機器上限が250℃なら、機器は実行不能を明示するLAST_ORDER（火力不足）を返す。黙って250℃で成功扱いしない。要求・保証帯域・実行済み範囲・理由・観測時点を区別。機器の安全制御・定格・実行応答はメーカーの製品責任。目的に対する時間調整、予備加熱、スチーム/コンベクション、別機器、材料変更などの代替経路はAgency/専門家の競争領域。等価な仕上がりは未保証で実測する。危険な加熱やインターロック解除は探索候補にしない。LAST_ORDERはselected routeの限界であり、目的全体を否定しない。代替実行は既存authority/Execution Envelopeに従う。

専門レシピ、モデル、追加MoE、サブスク、買い切り、保守、純正/第三者Agencyを自由に販売できる。共通化は接続と失敗応答の契約であり、探索技や料理の好みの一律化ではない。

## 9. 実在fixture: OpenSourcePITETO
[OpenSourcePITETO](https://github.com/saitoomituru/OpenSourcePITETO/blob/084c41ab8de534834cdf8cf60f7ecb31f6face3d/README.md) の公開READMEには家庭設備での調理実験 v0.2 Experimental/EATABLE の報告がある。油で多孔質化、味付け、オーブンで追い乾燥、冷却という工程分離と、人間による状態観測・試食feedbackを持つ。210℃はオーブン設定値であり油温ではない。原資料の食品安全境界を維持し、加熱中の試食は安全に取り出し冷ましてから行う。

MAGI/FAMのテストケースとして以下を提案:
- Maxwell: 目的（美味しいポテチ）を設備・手段・レシピ固定より優先し、使えない機器/火力不足から別経路を残す。
- Uriel: 実際の機器能力、設定値と実温度、調理観測、異常停止、recipe revisionを区別。
- Raphael: Fry/Flavoring/Oven/Coolingの責務、家庭設備へのport、主観的な美味しさと安全の別scopeを保持。
- OAE: 人間の味覚評価、観測者/時点、機器状態、結果、unknownを保持。味が好みでも安全passにしない。逆も同様。
- 比較: 固定工程、代替工程、異なる専門モデル、火力不足、故障、通信断、拒否/unknown、再試行。人間が確認するmockから始める。実機自動制御は別User Gate。

### 9.1 目的の無断置換を検出するnegative fixture

要求: サクサクしたポテトチップス。安全なフレンチフライ（フレンチポテト）を出力しても、調理目的の達成はFAIL。食品安全のPASSを目的適合のPASSへ昇格させない。逆に目的適合は食品安全の証明ではない。以下は模擬状態であり実際の料理の安全判定ではない。

| 出力 | 安全評価（fixture入力） | 目的・品質評価 |
|---|---|---|
| サクサクのポテチ | PASS | PASS候補（人間の評価） |
| フニャるポテチ | PASS | 品質不足 |
| フレンチフライ | PASS | FAIL: 目的置換 |
| 焦げたポテチ | UNKNOWN/要評価 | FAIL |
| 火力不足のLAST_ORDER | 適切な停止 | 未達・別経路探索 |

Maxwellは目的のすり替えを検出、Urielは安全・実行・成果の証拠を分離、Raphaelは同じ芋という材料一致を料理の意味・目的同一性へ昇格させない。安全な別料理を提案することは可能だが、ユーザーが目的変更を承認しない限り元要求の完了とはしない。実行不能ならLAST_ORDERと理由を保持し、許可された代替工程を探索する。食品安全制約は解除しない。

「芋を焼けた」という原資料の調理報告と、MAGI・Atlantisのruntime自動制御成功は別。後者はNOT TESTED。本書から機器操作・学習・外部送信権限は発生しない。

### 9.2 オフライン検証（#80、#36、#45、#46）

[有限例のモデル](../../scripts/joint_review.py) と [回帰テスト](../../tests/test_joint.py) を `python3 -B -m unittest discover -s tests -p test_joint.py` で実行する。
380℃の架空要求とPITETOの工程は別の例である。

- 参照遷移の有無、版の一致、客観記録を返す能力、許可（有・無・不明）、上限（不明・250・380・400）を全96通り組み合わせた。実行計画の候補に残るのは前三条件と許可が揃い、上限が380か400の2通り。実行成功を返す経路はない。
- 上限250なら他の停止条件も含めて記録し、380の要求と準備済み範囲を維持する。別経路に元経路の許可は移らない。停止を観測しただけでは全経路の故障やモデル原因を確定できない。
- PITETOではFry、Flavoring、Oven、Coolingを別工程として読む。試食と安全の組合せ15通りで、安全な別料理、評価欠損、好みどおりで安全不明を区別した。食感は模擬入力で、実際の味覚や温度を測定していない。

## 10. 商業とサポート境界
自社最適化hostとSphere系部品を組み合わせる商業ディストロ、独自SDK、商業store、専用model、保守契約を各ライセンスの範囲で許容する。純正品の選択も自由。公式系譜/orthodoxy等の表示は既存lineage規約を別途参照し、単なる互換/利用にOrigin認可を要求しない。研究所は全家電や全モデルの保証を引き受けない。製品の保証帯域・保守・適用法令は当事者が負う。共通契約と贈与コモンズを一社へ排他的に囲い込まない。Non-Exclusive Seed Stewardと整合。収益予測や製品完成を主張しない。

## 11. 検証と資源gate
- [ ] ASTRO帰還UX: 同じstore/異なるmodel、異なるstore/同じmodel、C拡張/縮退、config欠損、ユーザーの同一性認知。
- [ ] Atlantis: A通信断、B接続劣化、C実行不能、MAGI自体障害、別Agencyへの波及、OS再起動からの復旧。
- [ ] AAE: N/d/r/k/P分離、model別IF、個別/組合せ介入、凍結base、蒸留、必要火力・artifact/rollback。
- [ ] IoT: AAE-only、ASTRO standalone、provider直結、異種host、offline/local-only、通知の最小開示。
- [x] LAST_ORDER: 380/250℃のmock、partial execution、unknown、誤成功防止、代替経路、authority。
- [ ] PITETO: 原資料pin、手動/模擬実行、三Position独立receipt、味覚/物理安全の別評価。安全なフレンチフライをポテチ要求の成功に誤昇格しないnegative fixture。
- [ ] Solution系列: 1 personal / 2 SOHO・home server・PC / 3 MMO client / 4 DCの配置と既存Context責務を照合し、同時配置・host非依存・SDK交換を確認。
- [ ] 独立実装・商業ディストロの互換宣言、license/lineage、責任境界。

資源待ちのAAE学習・実機・HPCはCompute Requestへ。先に文書・mockを進められる。既存stage/正式release座標を変更しない。実装済みartifactと研究仮説を別表示する。

## 12. 参照・監査限界
- [Portable Civilization #47](https://github.com/saitoomituru/ZeroRoomLab-manifest/issues/47) / [責務分割 #21](https://github.com/saitoomituru/ZeroRoomLab-manifest/issues/21)
- [Sphere Context OS責務座標](../theory/sphere-context-os-responsibility-coordinate.ja.md)
- [エッジAI主権](edge-ai-sovereignty.ja.md) / [ASTRO・AAE milestones](astro-aae-development-milestones.ja.md)
- [Weaver A/B/CとOAE（10月22日保留判断を含む）](../theory/weaver-abc-evidence-scope-and-oae.ja.md) / [読解ガード](../operations/infoton-abc-open-scope-agent-guard.ja.md)
- [Trion Bond原資料 v0.0.1β](../../note/20260708-1400__FOLD7G_TRION_BOND_PROTOCOL.md)
- [贈与コモンズ](../operations/gift-commons-lineage-and-local-world-extension.ja.md) / [FUNDING](../../FUNDING.md)
- [ASTRO #7](https://github.com/saitoomituru/SphereASTRO/issues/7) / [AAE #11](https://github.com/saitoomituru/Sphere-aae/issues/11) / [Atlantis #19](https://github.com/saitoomituru/SphereOS-Atlantis/issues/19) / [Atlantis #38](https://github.com/saitoomituru/SphereOS-Atlantis/issues/38)
- [PITETO](https://github.com/saitoomituru/OpenSourcePITETO)

初稿時の記録（§9.2追加前）

Declared position: Buddy Reviewer / deployment整理。Position-talk risk: vendor固定、全stack強制、商業KPIの目的化、UXをhashへ還元、PITETOの実測を自動制御へ昇格すること。三Positionは手動観点整理のみ。正式resolver/source deck未実行（SOURCE-BLOCK、正式MAGI監査未完）、historical OAEはunavailable。採用・実装・予算・他repo変更はUser Gate。本書はレビュー候補であり制定済みschema/稼働保証ではない。
