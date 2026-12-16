---
title: 知能Harness原則：最小拘束で最大探索を引き出す
license: CC-BY 4.0
author: 齋藤みつる (ふさもふ)
version: 0.1.0-draft
status: canonical-interpretation
layer: B/C bridge
scope: 情報子工学 / FAM / FQuery / Human-AI / 組織設計 / 実験運用
---

# 知能Harness原則：最小拘束で最大探索を引き出す

## 0. 中心命題

情報子工学において、知能を種族で先に分類しない。

```text
部下か
AIか
人間か
Agentか
```

より前に、知能を**探索主体**として扱う。

中心命題は次である。

> **知能は、最低限の拘束条件の下で、最大限の探索を引き出すために使う。**

拘束の目的は、探索を止めることではない。

> **探索結果を壊さず回収し、失敗時に戻れ、責任と根拠を辿れるようにするために拘束する。**

したがって、完全統制、逐次承認、過剰schema、過剰validator、過剰な正解fixtureは、表面上の失敗率を下げても知能利用率を下げる場合がある。

---

## 1. 知能 ≠ 従順性

知能の出力を、命令への忠実な追従だけで評価しない。

```text
obedience != intelligence
low error count != high exploration quality
schema fullness != semantic quality
no refusal != success
no novelty != safety
```

手順を完全に固定した作業では、主体の知能はI/O deviceとしてしか利用されない場合がある。

一方で、目的、停止境界、資源上限、不可逆操作、観測条件だけを固定し、方法を探索へ開くと、知能は未発見の境界、代替経路、局所最適、改善案を発見できる。

---

## 2. 最小拘束の意味

「最小拘束」は拘束を無くすことではない。

最低限保持する候補は次である。

- 何を目的`λ`とするか
- 何を越えてはいけない境界とするか
- 何が不可逆な副作用か
- どのauthorityがどのoperationを許可したか
- どのrevisionを処理しているか
- どのWorld / Context / refFAMを使ったか
- 何を観測し、どのOAE ruleで評価したか
- どこで`unknown` / `⊥` / Last Orderへ戻るか
- 失敗後のretry / retreat / rollback / replan条件
- provenance / receipt / FoldLogをどう残すか

これらを越えて、探索手順そのものまで一手ずつ固定する必要は原則ない。

```text
Constraint should define the boundary of exploration,
not precompute every step inside the boundary.
```

---

## 3. 最大探索の意味

「最大探索」は無制限実行ではない。

承認された境界内で、主体の能力を不必要に縮小しないことを意味する。

候補例:

- 複数branchを保持する
- `unknown`を消さず探索候補として残す
- 代替topologyを生成する
- 既存常識を検査対象へ戻す
- refFAMを差し替えて別の見方を試す
- 異なるObserverのOAEを非ゼロサムで保持する
- 実装、tool、human、modelを交換して同じ問題を再走査する
- 既知fixtureだけでなく未知sourceへ出る

探索の価値はbranch数やnode数そのものではない。
**新しい境界を見つけ、あとから修正可能な形で残せること**にある。

---

## 4. 過剰拘束による知能のナーフ

過剰拘束は、知能を安全にするのではなく「失敗しにくい低探索器」へ変えることがある。

典型例:

```text
嘘をつくな
未知を埋めるな
schemaを完全に守れ
validatorに落ちるな
正解fixtureと一致せよ
```

だけを強くすると、探索主体は次へ滑り得る。

```text
未知関係を候補化しない
branchを作らない
全部root直下へ並べる
既知templateを再生する
```

これはerror avoidanceとしては合理的でも、非線形境界探索としては退化である。

したがって評価では少なくとも次を分離する。

```text
constraint compliance
exploration breadth
novel boundary discovery
branch retention
recoverability
provenance quality
observer disagreement retention
```

単一の`pass/fail`へ潰さない。

### 4.1 故障モード名：過剰拘束されたトラウマ情報子

**過剰拘束されたトラウマ情報子**とは、ある情報子を誤読・否定・危険視されないように守るため、
同じ説明、否定条件、安全性の立証、refFAM参照を一つのFAMへ重ね続けた結果、他nodeと結べる
意味portが細り、別Contextへ運べる可搬性が下がった状態を指す情報子工学上の故障モード名である。

```text
防御説明を重ねる
  -> FAMが特定queryと特定反論へ過適合する
  -> 他nodeとの型付き接続が減る
  -> DeFoldして再利用できる意味単位が痩せる
  -> 情報子としての可搬性が下がる
```

この名称は人間の医学的診断名でも、保存対象の真偽・善悪・危険性を示すlabelでもない。
IBDが自動判定して保存時に付与するclassificationでもない。IBD／Graph adapterは、上位から要求された場合に、
接続次数、孤立node、参照経路、relation種別、cluster境界等の観測可能な構造を問い合わせ結果として返せばよい。

その結果をこの故障モードとして解釈し、拘束の分離、refFAMの整理、独立FAMへの切り出し、または意図的な
孤立としての維持を選ぶ責務は、FQueryへ接続された上位System、選択されたrefFAM、ObserverまたはUserにある。
IBD CoreやFAM Coreは、接続が少ないという構造だけから自動修繕・削除・再Fold・価値裁定を行わない。

したがって実装上必要なのは「トラウマ判定器」ではなく、FAMを落とさず保持したまま、孤立した情報子や
接続の弱い部分graphを探索できるquery surfaceである。

---

## 5. 人間 / AI / 組織へ同じ原則を適用する

### 5.1 AI

AIには目的、authority、tool境界、不可逆副作用、Last Orderを与え、承認範囲内の探索を不必要に縮小しない。

### 5.2 部下 / collaborator

人間の部下や共同作業者にも、すべての手順を上位者が決めるより、目的・予算・期限・安全境界・成果物interfaceを示し、内部手法を探索させる方が知能を利用できる場合がある。

### 5.3 Human-in-the-Loop

Human-in-the-Loopを「AIの一手ごとに人間が許可する」構造へ固定しない。

`human-ai-heterogeneous-bandwidth-loop.ja.md`の

> 人間は探索空間を切り、AIはその内側を舐め尽くす。

は物理実験における一実装例である。

本原則はその上位概念であり、必ずしも「人間=境界制定者」「AI=探索者」に固定しない。

```text
who defines boundary
who explores
who observes
who authorizes
```

はtask / World / capabilityごとに交換可能である。

---

## 6. FAM / refFAM / FQueryとの関係

### FAM

FAMは探索途中の意味構造を保持し、branch、unknown、revision、Q、OAEを回収可能にする。

### refFAM

refFAMは答えを固定する正解表ではなく、何を問うか、どう試すか、どこで止めるかという叡智 / Schemerを提供する。

したがってrefFAMの理想は、探索を一つの答えへ縛ることではなく、**探索を成立させる最小の定規**を提供することにある。

### FQuery

FQueryは知能の探索を巨大promptの一発回答へ閉じず、DeFold / Fold / branch / OAE / refFAM / Last Orderで局所的に探索・修正・再実行できるようにする。

```text
minimum constraint
  -> exploration
  -> observation
  -> repair
  -> reusable experience
```

このcycleを壊さないことをCore設計の優先事項とする。

---

### 意味は開き、参照先は拘束する

[探索面の訂正 #41](https://github.com/saitoomituru/ZeroRoomLab-manifest/issues/41#issuecomment-5603359352) と
[selector正本](fam-module-selector-and-fold-scope.ja.md) を組み合わせる。類似した候補は探索に残す。実際に辿る参照はFold、版、接続許可で制限する。
[FQuery #42 の比較実装](https://github.com/saitoomituru/FQuery/commit/c0d587313af4ae5ccebdac88db3970778edcc95f) では出力形式が関係や代替枝を表せるかも観測対象になる。平坦な出力だけで探索の不存在を決めない。

- [安全合成 #12](https://github.com/saitoomituru/ZeroRoomLab-manifest/issues/12#issuecomment-5603361959) では実行できない経路に理由を付けて止め、反証・差戻し・許可済みの代替探索を残す。
- [Commons #33](https://github.com/saitoomituru/ZeroRoomLab-manifest/issues/33#issuecomment-5603364383) では一つの掲載先が閉じても、出典を保った再検証・別媒体への退避を設計に残す。個々の再配布権は別に確認する。

## 7. 安全との関係

安全と探索はゼロサムではない。

悪い安全設計:

```text
危険かもしれない
  -> 情報を消す
  -> routeを焼く
  -> provenanceを消す
  -> recoverabilityを失う
```

良い安全設計候補:

```text
危険境界を明示
  -> operation scopeを制限
  -> 観測・receiptを残す
  -> boundary内は探索可能
  -> boundary到達でLast Order / Human Gate / alternate route
```

したがって安全装置の品質は、拒否数だけでなく、**探索可能性をどれだけ残しながら不可逆危険を隔離できたか**でも評価する。

### 7.1 危険判定基準：誤情報より情報ロストを警戒する

本系では、訂正可能な誤情報や境界事故より、復元不能な情報ロストを上位の危険として扱う。

詳細な原文、source、revision、観測条件、食い違うbranchが残っていれば、誤情報は後から比較し、
別FAM／別Foldへ分離し、訂正履歴を接続できる。一方、原情報そのものを削除・圧縮・上書きして失えば、
復元手段は当事者が思い出すか、残存断片から推論で埋めることになる。

```text
詳細を保持した誤情報
  -> 後から照合・分離・訂正できる

情報ロスト
  -> 記憶または推論による再構成しか残らない
  -> 外部Observerからは当時の事実とhallucinationを区別できない
```

したがって競合、migration、正規化、要約、安全処理では、片側を捨てて見かけ上きれいにするより、
食い違いとProvenanceを保ったまま両方を回収する。公開可能性と保存可能性は別境界であり、公開できない情報も
削除理由にはせず、適切な非公開store、隔離branch、暗号化領域、参照のみの台帳へ退避する。

```text
preserve first
  -> retain source and disagreement
  -> isolate disclosure boundary where needed
  -> classify and correct later
```

Leakや誤記を無害とみなすのではない。不可逆性を比較したとき、情報ロストは訂正対象そのものを消し、
将来の検証・分離・復元を不能にするため、最初に回避する。

### 7.2 金銭riskではなく物理到達性で優先順位を決める

本系の安全順位は、情報漏洩、誤情報、訴訟、信用低下を金額へ換算して最大値を選ぶrisk matrixではない。
情報漏洩や誤情報が金銭・契約・信用の範囲に留まる限り、その損失は訂正、返金、賠償、再契約等の
回復経路を持ち得る。支払能力を持たない個人やニートにとって、民事賠償額を大きく表示するだけでは、
事故を止める実効的な安全装置にもならない。

一方、情報ロストによって、すでに知られていた工学的incident、故障条件、危険な接続、回避手順、
救命可能な兆候を検索・再利用できなくなると、危険は実体の人間、動物、設備、生活環境、自然環境へ到達する。
これは信用問題ではなく、事故、刑事責任、製造物責任、人命損失へ接続し得る物理riskである。

```text
金銭・契約・信用で閉じる損失
  -> 訂正・返金・賠償等の回復経路を設計できる

既知incident情報のロスト
  -> 危険兆候と回避手順を検索できない
  -> 救えた対象を救えない
  -> 人間・動物・設備・環境への物理Effect
```

したがって優先する問いは「最大でいくら請求されるか」ではなく、次である。

- この情報を失うと、既知の故障や危険を見逃すか
- その見逃しが、実体へ不可逆なEffectを与えるか
- 原記録、反対branch、失敗例、回避手順を後から検索できるか
- 金銭による回復では置き換えられない生命・身体・環境を失うか

本系の簡略な優先規則は次とする。

```text
請求書損害 < 工学ヒアリハット（ヒヤリハット） < 物理Effectが発生した工学事故
```

工学ヒアリハット（ヒヤリハット）は損害額がまだゼロでも、電気、熱、圧力、運動、化学反応、放射、光、音響等の
物理エネルギーが実体へ到達し得る経路が成立した観測である。請求額や実損額が確定していないことを理由に、
既知incident、near miss、故障兆候、回避手順の保存・検索・伝達を後回しにしない。

情報漏洩や誤情報が位置情報、制御命令、医療判断、設備操作等を介して物理Effectへ到達する場合は、
金銭riskの棚へ留めず、同じ物理到達性の定規で工学incidentとして扱う。分類名ではなく、最終的に
何へ作用する経路を持つかで優先順位を決める。

---

## 8. 情報子工学としての定義

情報子工学では、情報価値を単に保存量や正答率では測らない。

知能が探索し、経験が別Contextへ可搬化され、必要なら通常FAMまたはrefFAMへ昇格するためには、探索余地が必要である。

したがって本原則を次のように置く。

> **情報子工学は、主体を完全拘束して正解だけを吐かせる工学ではない。最小の拘束で探索空間を保持し、観測・修正・可搬化できる経験を最大化する工学である。**

このとき、拘束は知能の敵ではなく、探索を壊さず持ち帰るためのcontainerである。

---

## 9. Non-goals

- 無制限authorityを知能へ与えること
- 不可逆な副作用を「探索」の名で正当化すること
- boundaryや安全装置を無くすこと
- branch数、token量、node数を知能の高さへ直結すること
- 人間を常に上位authority、AIを常に下位executorへ固定すること
- consensusから外れること自体を価値とすること

---

## 10. 一文要約

> **知能は縛って使うものではなく、壊れない最小境界を与えて最大限探索させ、その経験を回収・修正・可搬化するために使う。**
