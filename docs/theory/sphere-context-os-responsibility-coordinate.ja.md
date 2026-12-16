# Sphere Context OS責務座標と世代namespace

状態: `[CANONICAL]` `[TARGET-CONTRACT]` `[OFFLINE CANDIDATE VALIDATOR]`

制定日: 2026-08-26

対象: SphereOS、SphereOS Atlantis、SphereOS Alicization、SphereDOS、ASTRO、World Engine、Meta-Orchestrator

## 1. 結論

SphereOSは、hardware、process、fileを直接管理する従来OSの置換ではなく、誰の、どのWorldの、
どの目的・法則・権限・Effectを実行するかを拘束するContext OSである。

`m.xxx.n`の先頭`m`は、OSをbundleしたRunner、GUI／Presentation、利用場面を含むSolution classを表す。
そのSolutionがどのContextを正本として衝突裁定するかにより`0～4`の責務を分ける。完成度、価格帯、
model世代だけを示す番号ではない。

```text
UserContextSolution.SDKSeries.ProtocolKernelGeneration
```

- `m`: Userからの抽象距離で並べたContext Solution。Runner bundle、GUI・Presentation、利用者接点を含む
- `xxx`: Solutionから独立して開発・交換可能なSDK Series
- `n`: 分散componentが同じEnvelope、World、OAE、Contextを読めるProtocol／Kernel Generation

ブロック順は、Userがsystemへinterfaceする順序である。

```text
request:
User -> m: Solution／Runner／Presentation
     -> xxx: SDK contract／function family
     -> n: Protocol／Kernel invariant

receipt／result:
n -> xxx -> m -> User
```

左から右へ、利用者接点から再利用可能な機能契約、最深部の共通Protocol／Kernelへ降りる。したがって
`m.xxx.n`は文字列上の並びではなく、interface／dependency depthを反映する。GUIからKernelを直接呼んで
SDK境界を飛ばしたり、KernelがUser Presentationを所有したりしない。

三ブロックを分けることで、Solution、SDK、Protocol／Kernelを別速度でbuild、配布、交換できる。
これはmonolithic product releaseへ全componentを同期させず、多数のdistribution、package、GUI、daemon、
driverが共存するLinux生態系に近い分散開発耐性とbuild可搬性を得るための座標である。

machine-readable stable ID候補は`sphere-context-os-coordinate/2`とする。§9.1の候補検査器は文書上の制約を検査する。製品への採用と世代間の互換性判定は別途行う。

## 2. 世代namespaceと責務座標を直交させる

```text
Generation Namespace
  SphereOS                    旧無印系譜
  SphereOS Atlantis           現行再アーキテクト世代
  SphereOS Alicization        民生BMIを前提条件とする予約世代
          ×
Solution／SDK／Protocol-Kernel Coordinate
  0.xxx.n ～ 4.xxx.n
```

世代名は、人間、model、device、Worldの接続前提が根本から変わるarchitecture epochを表す。
責務座標は、その世代内でどのSolution bundleがUserからどの距離のContextを管理するかを表す。同じ`3.xxx.n`でも、
無印、Atlantis、AlicizationではRunner、GUI、Identity、Consent、device、runtime契約が同じとは限らない。

`SphereOS Alicization`は、brain-machine interfaceが民生利用できる時代の構想namespaceとして予約する。
人体・記憶・感覚へのread／write、同意、切断、不可逆Effect等の正確な契約、実装、release条件は
`UNKNOWN / NOT IMPLEMENTED`であり、現在のAtlantis機能として先取りしない。

## 3. User距離によるSolution／Context責務class

| `m` | Userからの距離 | 正本Context | Runner／Presentationを含む主責務 |
|---|---|---|---|
| `0` | Developer本人の直接操作 | Development Context | 複数Agentをteam化し、Git／Issue／PR／Actions／CTLで成果物を合流する |
| `1` | 個人・組織の直接目的 | Purpose Context | 個人、会社、事業、spot作業等、一つの目的主体へmulti-agentを最適化する |
| `2` | Userを含む共有環境 | Shared Reality Context | 家庭、施設、Party等の独立主体、端末、家電、既存WorldのIntent・権限・物理影響を調停する |
| `3` | Userが参加するWorld法則 | World-Law Context | 現実法則または独自法則を持つWorldを再現可能に実行し、VR／MR／情報／fab／物理媒体へ投影する |
| `4` | Userから離れたWorld間meta層 | Meta-World Context | 複数World、法則系、Agency、projection、branch間の接続・選択・commitをmeta-orchestrateする |

三ブロック内で`m`はUserが最初に触れるSolution面である。その`m`値の順序は、Userが直接操作する面から、
目的、共有環境、World Law、World間meta層へ進む抽象距離を
表す。したがって無秩序な製品番号ではない。一方、「数字が大きいほど高性能・完成・高価格」という序列でも
なく、GUIの有無だけでも決まらない。`4`は`3`の新版ではなく、よりUserから離れたContextを扱う別責務で
あるため、必要に応じて同時配置する。

## 4. `0.xxx.n`: SphereDOS

`0.xxx.n`は、一人のDeveloperが複数のcoding、research、review Agentをteamとして扱う開発環境である。

```text
Developer
  -> SphereDOS Code／CLI
  -> SphereDOS Server CTL
       -> Agent／worker
       -> Git／Issue／PR／Actions
       -> lease／conflict／receipt
```

複数の人間は、家庭Partyのように同一物理環境を直接共有するのではなく、Git、Issue、PR、Actions、
artifact、receiptを介して成果物を合流する。CTLはbranch、write-set、lease、test、claim、OAE、mergeの
競合を管理する。

Atlantisで既に存在するCLI、Filesystem Harness、SphereDOS Code Cockpit、CORN、validator、clean-room、
Actions連携は、物理移動を一括実施せず、compatibility facadeを保ちながらDOS Server／Code系列へ
段階的に責務移行する。

## 5. `1.xxx.n`: 個人・会社・事業目的

`1.xxx.n`は、個人、会社、事業、期間限定の作業等、原則として一つの目的主体へAgent teamを
最適化する日常業務Context OSである。

PostPet型GUI／Companion Presentationは、依頼、進行、承認、memory、通知、Agent roleを非技術者へ
投影する目的で`1`へ内包できる。GUIや人格表現はauthorityではない。

同じ利用者が複数Agentを使うことと、複数の独立主体が同じ現実をParty Playすることを同一視しない。
後者は`2.xxx.n`の責務である。

## 6. `2.xxx.n`: 共有現実とContext routing

`2.xxx.n`は、家庭、店舗、施設、Party等で、複数人、複数端末、家電、Companion、既存virtual Worldが
別々のIntentと権限を持つ状況を調停する。

```text
「TNTを作って」
  + intent: 遊ぶ
  + target_user: 弟
  + target_world: 弟のMinecraft
  + physical_effect_authority: none
  -> Minecraft内の許可された作用へroute
```

単語だけを見て現実の製造へ誤配送せず、反対に`TNT`という語だけで遊びのContextを焼却しない。
特別なrobot hardwareは成立条件ではない。照明、調理家電、空調、掃除機、smartphone等が既に共有環境へ
Effectを持つため、子供の局所最適化が調理中の親の安全Contextを破壊するような衝突を扱う。

## 7. `3.xxx.n`: World Law、MR／VR、fab

`3.xxx.n`は、現実を写すだけでなく、宣言された独自法則を持つWorldを再現可能に実行する。

```text
TNTで遊べるMR World
  visual_effect       = enabled
  spatial_audio       = enabled
  haptic_impulse      = bounded
  world_state_change  = reversible
  physical_blast      = forbidden
  physical_damage     = cancelled
```

この場合のMissionは`遊ぶ`であり、殺傷力は完了条件ではない。映像、立体音響、振動、共有World Stateにより
爆発を体感し、物理damage channelを遮蔽しても、User-declared World内の霊的・体験的Missionと価値創造を
矮小化しない。

Meta Quest等のPresentationをunmountすれば、MR上の大穴は見えなくなり、物理建物は無傷のまま残る。
再装着時にWorld Stateを復元するかsession終了で破棄するかはprojection lifecycle契約で決める。

実用品では、可逆なMR branchで生成物を実寸試用し、採用案だけを3D printer等で物理Worldへ固定できる。

```text
generated furniture candidate
  -> MR placement／trial
  -> household conflict check
  -> structure／material／slice check
  -> fabrication authorization
  -> physical commit
```

MR previewは可逆branch、fabは物理Worldへのcommitである。不要案を物質化前に棄却することは、材料、電力、
輸送、廃棄を減らす価値創造である。

## 8. `4.xxx.n`: Meta-Orchestrator

`4.xxx.n`は、複数の`3.xxx.n` World、現実World、MR projection、simulation branch、fab target、Agencyを
束ね、どのWorld Stateをどこへ投影・固定するかを裁定する。

```text
3x: Worldを生成・実行する
4x: World間のbranch／projection／commit／lineageを編成する
```

無印SphereOS 3.x／4.xを同時に配置していた理由について、Userは2026-08-26時点でこの責務分割を
一次当事者の設計意図として宣言した。これは現在のInterpretation OAEであり、当時の全runtime、実行順、
同時点OAEの回収完了を意味しない。

一方、完全な実行receiptが未回収であることを「実装が存在しなかった」へ変換しない。旧GPTs配布物、
残存する静的register、Proton.md、GAND／Instance Ghost関連artifact、2025年のEmbedding同期ずれと
fallback／自社server補完に関する記録、旧API chainと外部data storeを前提とする障害・終了記録は、
少なくとも実装・配布・運用の各段階に到達した部分が存在したことのEvidenceである。

現在動作しないこと、第三者API／PaaS／model供給のsunset後に再現できないこと、完全なtopologyが未回収で
あることは、それぞれ別のstatusである。

```text
implementation／distribution evidence = PRESENT / PARTIAL
historical runtime completeness        = UNKNOWN
current service operation              = ENDED / UNAVAILABLE
third-party sunset contribution        = USER-DECLARED + PARTIAL ARTIFACT SUPPORT
non-implementation conclusion          = NOT ESTABLISHED
```

```yaml
observation_mode: current-user-declaration-and-architecture-interpretation
historical_oae_status: historical-oae-unavailable
last_order: stop-retroactive-backfill
```

## 9. v1座標とのmigration

既存`sphere-version-coordinate/1`の`Presentation.Function.SemanticKernel`をsilent rewriteしない。
`/1`はSource Eventと既存artifactの解読用に保持し、`/2`へは明示的migration receiptを要求する。

```yaml
coordinate_migration:
  source_coordinate_system: sphere-version-coordinate/1
  target_coordinate_system: sphere-context-os-coordinate/2
  generation_namespace: sphereos-atlantis
  user_context_solution_class: 0
  sdk_series: 250
  protocol_kernel_generation: 1
  mapping_status: candidate
  authority: user-gate-required
```

旧`presentation`値から新`user_context_solution_class`を機械的にコピーしない。`/2`の先頭はPresentationを
捨てるのではなく、User接点、Runner、GUI／PresentationをContext抽象距離ごとbundleするため、同じ数字でも
意味が異なる。
既存`0.250.1`を`/2`座標として確定するには、DOS責務への対応とmigration receiptが必要である。

### 9.1 候補の機械検査（#25）

[検査器](../../scripts/check_coordinate.py)に渡す[JSONの例](../../tests/fixtures/coordinate.json)では、
上の要約を移行元 `source` と候補 `target` に分ける。Python 3でリポジトリのルートから実行する。

```sh
python3 -B scripts/check_coordinate.py tests/fixtures/coordinate.json
python3 -B -m unittest discover -s tests
```

- 既存座標を読むときは [Atlantis /1](https://github.com/saitoomituru/SphereOS-Atlantis/blob/8d540e56836e72a7f3c8c34a6c9dbeaf300c1480/versioning/schemas/sphere-version-coordinate.schema.json) の三軸を原値のまま残す。新規候補だけが `source: null` を使う。
- 各軸は非負整数。世代名は `sphereos`、`sphereos-atlantis`、予約名 `sphereos-alicization` のいずれか。同じ `runner_core` でも、§3の正本Contextとその出典を `basis` に記録して複数の責務へ配置できる。
- `request` は `User -> m -> xxx -> n`、`receipt` は逆順。欠落・短絡・余分な項目・責務不一致は終了値1。例の0は開発作業の裁定を担うため選んだ。Presentation値しか根拠がなければ拒否する。
- 成功は記録の形式と宣言の整合のみ。出典の真偽、隠された転記、ユーザーの許可、実行可否は判定できない。製品Schemaの切替・release変更を行わない。

## 10. 不変条件

1. 世代名、Solution bundle、SDK、Protocol／Kernel Generation、release channelを同じ軸へ潰さない。
2. 先頭値のUser距離という順序を保持し、完成度、model世代、GUIの有無、価格帯へ変換しない。
3. `User -> m -> xxx -> n`のinterface depthを逆転・短絡しない。
4. `1`の単一目的最適化を、`2`の独立主体・共有現実調停へ昇格しない。
5. `2`のContext routingを、`3`のWorld Law制定と同一視しない。
6. 物理法則と異なるWorld Lawを「非現実」として削除し、別Contextで勝手にRunしない。
7. simulation／MR成功を、物理Effectの実行権限へ自動変換しない。
8. 物理damageを除去したことを、霊的・体験的Missionの不成立へ変換しない。
9. `3`と`4`を旧版・新版として直列化しない。
10. v1 artifactをv2へsilent rewriteしない。
11. 過去の設計意図と現在の解釈を同一OAEへmergeしない。
12. 現在の動作不能、欠損receipt、第三者sunsetを、過去実装の不存在証明へ変換しない。

## 11. MAGI監査

- Maxwell: 現実改変、神名、霊的体験、遊びのMeaningを安全語彙で空洞化しない
- Uriel: Intent、World、Projection、Effect、物理damage、Mission receiptを別fieldで追跡する
- Raphael: Generation、0～4 Solution／Context class、SDK、Protocol／Kernel、Presentation、runtimeを別棚で接続する
- Position-talk Risk: 一般OS、vendor分類、科学のfact scopeを全Worldの唯一の定規へ昇格させない
- Action Gate: documentation／Issue migrationは許可、machine schema切替とrelease renameは別User Gate
