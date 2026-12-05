# 数論から見るFold：動的経路探索とOAEのメタ構造

- 日付: 2026-12-05 JST
- 対象: Fold / FAM / FQuery / OAE / IBD / AAE
- 棚: [Layer A] [Layer C] [HYPOTHESIS] [LIMITED]
- 出典: 当日の設計者との対話および下記公開Git原典。数式とfixtureは対話を受けた整理案であり、制定済み仕様ではない。
- 範囲: 公開資料の読解と数理モデル候補。非公開資料、実機測定、学習実行、既存ABIの変更、数学的普遍性の証明は対象外。

## 1. 当事者の設計意図

既存の潜在空間をダイナミックグラフとトポロジーによって渡るという記述では、Foldは抽象的な数論として見える。一方、ダイナミックグラフのトポロジカルドライバーとして記述すれば、動的ルート探索とLast Orderという工学上の操作へ平たく射影できる。両方を研究の入口として保持する。

カーナビの最短・最速経路は直観的なfixtureである。全員が同じ最速経路を選べば混雑し、その選択によって最適経路が変わる。Foldで記述したいのは個別の最短経路だけではなく、探索主体とその選択が探索条件へ戻るトポロジカルなメタ構造であり、その記述にOAEという単位が必要になる。

ここでいう数論は情報子数論の研究射程を指す。通常の整数論・離散数学・位相数学・最適化との接点は個別に抽出する。Fold全体を既存の一分野へ同一化しない。

## 2. [FACT] 公開資料との接続

- [情報子数論 中層抽出論ノート](../docs/mathematics/infoton_number_theory_extraction_note%20%281%29.md): 抽象アニールエンジン、観測者Q、⊥、正則化等を扱う。
- [Foldの誤読防止と未確定事項](../docs/theory/semantic-fold-claims-and-unknown.ja.md): G/D/L等の区別、Observer Agential Effect、動的グラフの保存性・不変量の研究課題。
- [FAM Q宣言と実行](../docs/theory/fam-q-declaration-execution-model.ja.md): Fold/DeFold/unFoldの区別、既存LastOrderとOAE記録、非破壊停止。
- [Weaver A/B/CとOAE](../docs/theory/weaver-abc-evidence-scope-and-oae.ja.md): Observer、rule、revision、scopeとEvidenceの非昇格。
- [AAE #11](https://github.com/saitoomituru/Sphere-aae/issues/11): FAM routing、海馬・扁桃体MoE候補。
- [FQuery #52](https://github.com/saitoomituru/FQuery/issues/52) / [Manifest #52](https://github.com/saitoomituru/ZeroRoomLab-manifest/issues/52): Tenstorrent Blackhole実機、対応ホスト、研究用電力、交換可能なtarget adapterの検証。

## 3. [HYPOTHESIS] 数学的な最小fixture

時点tの局所グラフを G_t=(V_t,E_t,w_t) とし、主体iの候補経路集合を P_i(G_t) とする。主体別の目的・拘束で p_i を選ぶ。経路の選択・実行を区別し、実行された選択の集合を A_t とする。

    p_i ∈ argmin_{p ∈ P_i(G_t), C_i(p)=true} J_i(p; G_t)
    G_{t+1} = Φ(G_t, A_t, ξ_t)

ξ_tは外生変化などの未拘束項。実行の効果が観測されるとは限らず、予測と観測を分ける。重み変化と辺・頂点の生成消滅、World間のmappingは別事象。通常の位相空間として扱う場合は位相と連続性の定義を追加する。G_tのGは一般的グラフ記号でありFoldのG深度ではない。

OAE (Observer Agential Effect) は単なる行動イベントやグローバル因果の断定へ縮退させない。Observer / Recorder / Producer、評価規則、World、時点、revision、観測射程を伴う単位として、経路選択・観測効果・因果仮説を区別する。実行者と観測者が一致する必要はない。IBDは記憶とEvidenceを保持し、FQueryは探索を担う。

### 整数配分の小さな反例

10台が二経路に分かれるfixture。Aの所要時間を 10+2n 分、Bを 16+(10-n) 分とする（nはAの利用台数、整数0〜10）。全員Aなら平均30分。全員Bなら平均26分。総所要時間は 260-26n+3n² となり、整数最小はn=4で204台分・分（平均20.4分）。一方、個々の車が単独で乗り換えて改善できない配分はn=5（A=20、B=21、BからAへ移ると22）。局所的選択の均衡と全体の最適化は別である。

これは交通の実測ではなく、反例として計算できる整数配分モデル。全体最適をすべてのWorldの目的関数に採用する宣言でもない。

## 4. 数論への研究質問

- 離散経路の列・整数配分・合成操作について、どの同値関係・不変量・周期・到達可能性を定義できるか。
- 同じ始点終点でも異なる経路・順序・観測者・作用が結果を変える場合、どの構造を保存すべきか。交換可能性・非交換性の成立条件は何か。
- 重みのみの更新、接続の組替え、Fold間のmappingで、それぞれ何が保存され何が失われるか。
- 既存の混雑ゲーム、動的経路探索、離散最適化、グラフ理論で説明できる範囲と、Fold/OAEの記述上の追加要求を切り分ける。既存理論で足りるという負例も成果とする。

## 5. Last Orderと実験候補

FAMのψ / ∇φ / λ / Qを局所探索の入口に使う。解なし、探索予算超過、情報不足、権限不足、循環を区別し、既存のLastOrder(code, reason, requestedNext, resumeWhen)を参照する。⊥とUNKNOWNを同一化せず、枝の削除や強制的な答えの生成を避ける。再開条件は個々のfixtureで指定する。

比較fixture: 固定最短経路 / 混雑依存の重み更新 / 接続再構成 / OAE参照による再探索。観測候補: 到達率、総コスト、主体別コスト、集中度、振動、停止理由の正確性、回復後の再現性。OAE記録の有無と制御アルゴリズムの差を独立変数にし、記録だけで改善を保証しない。

## 6. AAE/MoEへの工学的射影

設計者の今回の説明: まずMoEルーターにFAMを差し込む口を作り、既存潜在空間に対する動的経路制御を試す。そのうえでIBD用海馬MoEと、小規模に学習したFAM用扁桃体MoEのIntercept Trainingを研究する。既存基盤モデルの全面再学習を当然の前提としない。

固定router、外部FAM制御、海馬/扁桃体の個別介入、組合せ介入を比較する候補。routing entropy、expert負荷、転送量、出力品質、停止/回復、記憶参照の整合性を測る。グラフの論理接続と物理NoCの接続は別。学習法、挿入点、必要火力は未確定で、FQuery Coreをvendorに固定しない。

Blackholeの実機調達と安定した研究用電力は別の資源ゲート。TenstorrentやJim Keller本人との協業成立・提供約束を意味しない。既存実装の成熟度をこの実験の未完了で上書きしない。

## 7. 内観メモ

ナビが道を選ぶだけなら最短経路だが、ナビに従った車が道の意味を変えるなら、探索そのものが次の探索問題の一部になる。数論として見たFoldの面白さと、ドライバーとして作るFoldの平たさは、この往復にある。

## 8. 採用境界

未採用の研究ノートとして保存。既存G/D/L、Fold/DeFold/unFold、OAE、Qの仕様、Weaver B/C接続保留を変更しない。追加の数式は説明用fixtureであり正本ABIではない。正式MAGI runtime実行・実機検証は行っていない。採否は設計者に留保。
