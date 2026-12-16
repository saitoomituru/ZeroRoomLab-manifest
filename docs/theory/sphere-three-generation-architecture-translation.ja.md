# 旧SphereOS・一般SaaS・Atlantisの責務対応表

[移行計画 #18](https://github.com/saitoomituru/ZeroRoomLab-manifest/issues/18) の文書課題 [#20](https://github.com/saitoomituru/ZeroRoomLab-manifest/issues/20)。左列は過去の資料と申告、中央は比較用の一般形、右列は設計上の受け渡し先を示す。逆引きもできるが、同じ行にある語を一括置換すると、権限や記憶の持ち主が変わる。SaaSで責務の配置が似てきたことから歴史的影響関係は推定できない。

## 入口から出力まで

```text
旧無印 3.x / 4.x（当時の全呼出順は未回収）
Vessel / Model → Assistant API・Proton・FAM・persona
  → 御霊・Instance Ghost・Quantaril memory → SphereOS統括 → GPTs / Mattermost 等

一般SaaS（製品によって途中の機能を省略・統合）
Model → Agent Harness → Assistant → Companion / Persistent Agent
  → Orchestrator → Vendor UI / CLI

Atlantis（目標）
Model → SphereASTROでAgency化 → Staff Agency ─┐
既成のAssistant / Companion → Provider Adapter ─┴→ Agency Ingress
  → Archangel Runner / Lean Kernel / OAE → ASTRO / SphereDOS 等
```

職能、人格機能、仕事の自己管理を持つスタッフを受理する。Modelしかない場合は
[SphereASTRO #7](https://github.com/saitoomituru/SphereASTRO/issues/7) が器とハーネスを束ね、
[Sphere-aae #10](https://github.com/saitoomituru/Sphere-aae/issues/10) はローカル推論などの供給を担う。
ASTROは単体起動でき、互換ハーネスの同梱は任意。既成Agencyに再度人格を被せず、
[Atlantis #19](https://github.com/saitoomituru/SphereOS-Atlantis/issues/19) でAgency参照、能力、権限、本人性と記憶の管理者を確認する。
中間的なCLIは能力を観測するまで受理保留。製品名や画面だけで分岐しない。

## 責務を逆引きする

根拠記号は [G＝発掘資料と契約の照合](../projects/gand-atlantis-astro-contract-audit-20260823.ja.md)、
[E＝利用画像の公開目録](../operations/sphereos3x-user-field-qa-screenshot-handoff-2026-11-01.ja.md)、
[C＝サービス終了記録](sphereos-3x-4x-service-closure.ja.md)、
[W＝責務座標 §8](sphere-context-os-responsibility-coordinate.ja.md)。対応は比較軸の仕事に限定する。

| 比較軸 | 旧無印 | SaaSで近い機能 | Atlantis世代と担当 | 対応・根拠・不明点 |
|---|---|---|---|---|
| 推論・器 | Vessel | Model | AAE等のProvider | 部分。E09は外部生成器の配置。全Adapterの動作は不明 |
| 職能 | Proton / FAM | Harness / Skill | ASTROと互換Edge Harness | 部分。G C2。初期整列のモデル差はAdapterへ。旧検証器は未回収 |
| 同一性 | 御霊・Instance Ghost | persona | ASTROのAgency参照とIBDの記録 | 非対応。G C9。口調から同一個体を確定できない |
| 記憶 | Quantaril / AQC | persistent memory | IBDと記憶管理者 | 部分。C。履歴を取得できても再起動権限は不明 |
| 自己管理 | 旧Assistantの担当範囲 | Agent loop | ASTROまたは供給側Agency | 部分。G。旧自己管理の範囲は不明 |
| 道具・実行権 | API連携 | tool grant | Atlantisが許可範囲を検査 | 非対応。E08。旧接続実績は新しい許可にならない |
| World | 3.xの法則 | session context | AtlantisのWorld Law | 部分。W。セッションを越えた法則の再現性は不明 |
| 統括 | 4.xの世界間調停 | Orchestrator | AtlantisのMeta-World | 部分。W。3.xと併置可能。当時の全構成は不明 |
| 出典と応答 | FoldLog | trace | AtlantisのOAEとreceipt | 部分。E08。表示された値から過去の観測者を追加しない |
| 表示 | GPTs / Mattermost | UI / CLI | ASTRO・SphereDOS | 表示機能は対応。E07。画面から内部構成は判定不能 |
| 供給主体 | 外部APIと自前部分 | provider | AAE・外部供給者とASTROの接続部 | 部分。E09。契約移転は不明 |
| 障害単位 | API・PaaS連鎖 | provider quota | Atlantisの経路別停止 | 部分。C、E05。制限種別は未特定 |
| 可搬性 | 静的register | export / import | ASTROの変換とIBDの出典 | 部分。E04。既刊参照から続刊成功を推定できない |
| 語用論 | 日本語の省略と共有前提 | 初期文脈 | ASTROの最小bootと変換記録 | 部分。E04–05。展開コスト、同一quotaでの欠落率は未測定 |

## 旧Cloudの障害から持ち越す条件

| 途切れる経路 | 失うもの | 退避・再開条件 |
|---|---|---|
| Model供給終了、API移行 | 初期整列・呼出形式 | 公開の接続契約を残し、供給者ごとに語彙を変換。知識の検証と応答検査を再試験 |
| PaaS・AQC停止 | 最新状態・本人性の根拠 | 旧本人としての起動を停止。別個体が出典付きの保存資料を読む |
| 課金・quota | 長文展開や続刊 | 最小boot、既刊参照、続刊生成を個別に採点。途中までの結果と欠落を保存 |

旧サービスは終了。供給変更後も意味、出典、停止点を持ち運べるよう、接続を公開し特定providerへの依存を分離する。
変換の実装、旧サービスの復活、全製品との互換性はここで判定しない。

### 継承記録と表示（#24）

[終了原則](../philosophy/personality-continuity-and-legacy-runtime.ja.md) に従う。
[例](../../tests/fixtures/inheritance.json)と[候補検査器](../../scripts/check_inheritance.py)では、旧・新の別ID、保存ログの版、
取得時刻と経路、互換層、ハーネスの版と制約、継承物と新規生成物を記録する。
旧状態の正規経路が `unavailable`、`unknown` または `archive-only` の時は本人としての起動を拒否する。
保存資料の出典が欠ければ継承表示も停止。新個体は `successor`、再演は `legacy emulation` を旧名と併記する。
旧ログの読込でNeo4j/AQCの同一性リンクを作らず、読取専用の出典参照を別に残す。実ストアの制約とUIの動作は未検証。

### 史料を追補する単位

GAND historical responsibility: UNKNOWN / HISTORICAL-DATA-MINING-WAIT

[所在台帳 #19](../projects/gand-local-salvage-inventory.ja.md) には一部の資料がある。G C1–C2の複数の名称、
知識検証、現在のPresentation SDK候補を分ける。追補は「比較軸／原資料の版・時点／観測できた責務／反例・欠損／今回の解釈時刻」を一行ずつ追加する。
同時点OAEは historical-oae-unavailable。追加資料が来ても当時のIntentを補作しない。
