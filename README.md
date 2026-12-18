[![License: Apache-2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![X: @K_chachamaru](https://img.shields.io/badge/X-%40K__chachamaru-black)](https://twitter.com/K_chachamaru)

**Code is Apache-2.0. Narrative, terminology, diagrams, and conceptual flavor are
CC BY 4.0. Use freely, but preserve attribution when carrying the flavor forward.**

**コードはApache-2.0、文章・用語・図解・世界観などのフレーバー層はCC BY 4.0です。
自由に利用できますが、フレーバーを継承して語る場合は出典を明記してください。**

詳細な適用境界は[ライセンス境界研究規約](docs/operations/license-boundary-research-policy.ja.md)、
第三者素材は個別表示を優先します。

# ZeroRoomLab-manifest

**ZeroRoomLab は、独立R&D、情報子工学・SphereOS、OSS／OSH、文化・神話、地域インフラを横断する研究所です。** このManifestは、実装の正本、未解決の仮説、実験記録、責務と権限境界を横断して辿るための公開入口です。単一の製品や政策提案を研究所全体の代表にしません。

ZeroRoomLabは、どう生き、何を探究し、どう表現するかを当事者自身が決められる条件を研究しています。私たちはこれを「次元主権」と呼びます。 [SphereOS・計測MCP・表現現場のオープンハードウェアを支える](FUNDING.md#次元主権の研究を支える)

**Fund the Baseload. Enable the Research. / 研究所のベースロードを支えてください。**

最優先の募集は研究所・お色気芸能（合法なNSFW神楽を含む）・常設法務の恒常的な基盤運営資源です。既存設備の正常稼働を支え、NPUや新規PC等の追加設備投資とは分けます。[資金調達の正本](docs/funding/README.ja.md#最優先募集恒常的な基盤運営資金ベースロード) / [GitHub Sponsors](https://github.com/sponsors/saitoomituru)。

Our first funding priority is recurring institutional core funding for the lab, erotic performance and cultural work, and standing legal capacity. Support normal operation of existing assets separately from additional NPU or PC acquisition. [Funding details](FUNDING.md#fund-the-baseload-enable-the-research) / [GitHub Sponsors](https://github.com/sponsors/saitoomituru).


**2026-12-18 通信停止時の支援受領 / Offline support intake:** 常用回線停止中は、ラボへの物理的な来訪・直接受け渡しが主要な代替支援経路です。来訪目的を尋ねられた場合は「YouTubeでふさもふ革命の実験動画を見ました」と実際の視聴経路を添えてください。[所在地・来訪案内・研究上の位置づけ](docs/funding/README.ja.md#2026-12-18-通信停止時の支援受領ラボへの物理アクセス)。

During the connectivity outage, direct in-person contributions at ZeroRoomLab are the primary fallback for support intake. When asked about your visit, explain that you watched Fusamofu Revolution's experimental videos on YouTube, if applicable. [Location, access guidance and research context](docs/funding/README.ja.md#2026-12-18-通信停止時の支援受領ラボへの物理アクセス). Online replies may be delayed.

**現物支援 / In-kind support (Amazon Japan):** [生命維持・研究所部材 / Life support & lab supplies](https://www.amazon.jp/hz/wishlist/ls/2HRYIAPD4FND5?ref_=wl_share) · [NSFW衣装・小道具・美術画材 / Costumes, props & art supplies](https://www.amazon.jp/hz/wishlist/ls/P8AS37S6KR88?ref_=wl_share) · [完成品機材 / Finished equipment](https://www.amazon.jp/hz/wishlist/ls/1TYYQP6JJQGDG?ref_=wl_share)。 [支援方針 / Funding details](FUNDING.md#in-kind-support-amazon-japan-wish-lists--現物支援)

**入口 / Quick paths:** [研究と設計の概要](docs/theory/semantic-fold-os-architecture.ja.md) · [Repository map](#repository-map) · [研究所の運用モデル](#manifest-operating-model) · [AIエージェント向け手順](#using-this-repository-as-an-ai-context-formatter) · [研究の継続・資金と現物支援](docs/funding/README.ja.md) · [政策提案・公開記録](#project-wide-publications-and-policy-proposals)

ZeroRoomLab is a one-person research studio and fabrication space
running out of an Edo-period farmhouse in Yamagata, Japan.

We build edge AI systems, live-production rigs, open hardware,
and shared registers that help humans and different AI agents work
without flattening engineering, culture, philosophy, and unfinished ideas
into one vendor's default worldview.

**ASTRO命名・創作動機・将来Hostの射程:** [鉄腕アトム／天馬博士、親子・親離れ、アップローダーとRayGAN-BMI](docs/theory/astro-naming-parenthood-and-uploader.ja.md)。命名の文化的由来と未選定ハードの研究候補を現行実装から分離して記録。

**Research history / 歴史的系譜:** [Sphere系列のAI安全アーキテクチャと商業化・研究資源史（日本語）](docs/theory/sphere-ai-safety-architecture-lineage.ja.md) · [旧Organization商業資料のRFC設計値／実測値読解規約（日本語）](docs/operations/legacy-organization-architecture-and-commercial-claims.ja.md)。旧HIPSTARの商業ピッチは完成品ベンチマークではなく、設計上限と実装資源の提案を含みます。現行の実測・保証値とは別レジスターとして読んでください。

**Organization / historical claims reading guide:** [旧HIPSTARの設計値・RFC上限・実測・AI安全研究史（日本語正本）](docs/operations/historical-organization-architecture-claims-and-ai-safety-lineage.ja.md). Old venture-facing architecture claims and fundraising visions must not be misread as measured production-scale performance, or dismissed because no production benchmark accompanies an architectural bound.

**Architecture reading path / 設計を先に読む：** [日本語正本：意味Topology → SphereOS → Fold-NIC](docs/theory/semantic-fold-os-architecture.ja.md) · [en-US interpretation](docs/theory/semantic-fold-os-architecture.en-US.md) · [日本語FAQ / claim boundaries](docs/theory/semantic-fold-claims-and-unknown.ja.md) · [en-US FAQ](docs/theory/semantic-fold-claims-and-unknown.en-US.md).

The cross-project architecture explains substrate-neutral processing gradients, unknown-preserving dynamic Folds, OAE as a managed resource, client-rich meaning portability, hardware neutrality, and the open commons. It is a design explanation, **not** a claim that every component has shipped. Japanese is authoritative; the en-US pages are review interfaces.

A core design lineage is:

**Spiritual Engineering → Infoton Engineering → Context Engineering / FAM / SphereOS Atlantis**

Here, Spiritual Engineering is an engineering philosophy, Infoton Engineering is the research domain,
and Context Engineering and SphereOS are implementation layers. The focus is the information-selection problem
*before* representation, discretization, and tokenization flatten meaning into data. This does not replace Shannon
information theory or claim a new physical particle; it investigates the upstream choices about what becomes
information at all. See [Spiritual Engineering and Infoton Engineering](docs/philosophy/spiritual-and-infoton-engineering.ja.md).

**Weaver A/B/C / research-scope reading gate:** [日本語：情報子工学の未拘束条件と証拠射程](docs/operations/infoton-abc-open-scope-agent-guard.ja.md) · [en-US interpretation](docs/operations/infoton-abc-open-scope-agent-guard.en-US.md) · [SELECT/MATCH/FIT and OAE theory](docs/theory/weaver-abc-evidence-scope-and-oae.ja.md). B/C inquiry does not presuppose a one-way sender/receiver chain, a particular carrier, or explicit packetization. This is an open research boundary, not an asserted physical discovery.

The lab does not run one linear roadmap.
It keeps many plans alive as branches, then mounts whichever branch becomes executable
when donations, shrine offerings, salvage hardware, surviving SDKs, compute, power,
or a verified interface arrive.

```text
many plans
  + changing resources
  -> choose a currently executable branch
  -> build, measure, document
  -> preserve the other branches for their next activation window
```

No fixed priority queue does not mean no plan.
It means the plan is resource-gated rather than capital-assured.
A branch that cannot run today is preserved, not declared failed.

## Infra-FIRE: build survival paths that do not require cash at every hop

**Infra-FIRE (Infrastructure FIRE)** is ZeroRoomLab's proposed field-research extension of Financial Independence, Retire Early. Rather than assuming a liquid job market and enough investments to purchase every survival service indefinitely, it investigates ownership, lawful access, fabrication, operation and repair of essential infrastructure as ways to reduce *mandatory cash dependency*. In a remote rural location, “just work a little more” is not necessarily a low-friction fallback.

Land, drinking-water wells, 3D-printed water-system components, agricultural water access, sneaker-grid 0.1.x survival power and local repair skills are research inputs, not declarations of complete self-sufficiency. Financial cash scarcity itself can be a common-mode tail risk, while physical assets also carry failure, safety, logistics, replacement and maintenance risks.

### Jomon Cultural Sphere 2.0 as community-scale Infra-FIRE

**A useful existing-category label for Jomon Cultural Sphere 2.0 is: _a community-scale implementation of Infrastructure FIRE_.** This is a translation layer, not a claim that FIRE literature already defines Jomon 2.0 or that the two concepts are identical.

Conventional FIRE primarily asks whether financial capital can make compulsory wage labor optional. Infra-FIRE extends the question to whether essential services can remain available without requiring cash at every hop. Jomon 2.0 extends that implementation boundary again from an individual household toward forkable lab / workshop / shrine / hamlet / village nodes and a shared commons.

```text
individual FIRE
  -> household Infra-FIRE
  -> ZeroRoomLab / workshop / shrine node
  -> hamlet / village Infra-FIRE
  -> Jomon Cultural Sphere 2.0 commons
```

In this mapping, **Infra-FIRE is an evaluation lens, not the whole civilization model**. Jomon 2.0 also carries governance, culture, meaning, licensing, provenance, education, production and capital-allocation layers. FAOC describes the fractal/autonomous node topology; OpenFAPTA designs a configurable merchant engine for credit creation from recovery potential and unexplored commons, with M-dimensional portfolios and externally chosen currencies and ledgers (current code: Python toys); Fold NIC explores network portability; SphereOS/FAM and related work handle meaning/context boundaries; physical microgrids, water and fabrication provide the field layer.


OpenFAPTA responsibility update (2026-10-21): [canonical Japanese design](https://github.com/saitoomituru/OpenFAPTA/blob/main/docs/theory/merchant-engine.ja.md) / [en-US reference manuscript](https://github.com/saitoomituru/OpenFAPTA/blob/main/docs/theory/merchant-engine.en-US.md). The configuration selects Fold topology, area measures, evaluation units, and exploration/allocation policies; settlement remains external.

See the [Infra-FIRE hypothesis, field boundaries, metrics and OSH release plan](docs/theory/infra-fire.en.md) and the [FAOC / Infra-FIRE node architecture map](docs/theory/faoc-infra-fire-node.ja.md).

**Proposed GitHub Sponsors milestone: $1,000/month recurring.** Funding at that level would allow budgeting for large-file distribution (Git LFS or alternatives), CAD/STL/3MF archival, reproducibility documentation, material/quality testing and staged release of eligible 3D-printed well/water-system parts as open-source hardware. This is a capacity goal, **not an automatic GitHub LFS unlock, a guaranteed release, or a promise that untested printed components are drinking-water safe**. The existing small Git LFS allowance can be used below that threshold.

> Don't just accumulate money to buy survival. Make survival less hostage to a money-shaped single point of failure.

## Fork the Lab. Deploy a World.

ZeroRoomLab is also exploring the lab itself as a **portable / forkable civilization stack**: not one canonical civilization image, but a set of micro-modules, contracts, Worlds, meanings, cultural layers, and physical systems that can be forked, configured, deployed, repaired, and allowed to diverge.

This extends an existing social and capital design lineage rather than replacing it. The **True NEET Whitepaper** (真ニートホワイトペーパー) describes Jomon Cultural Sphere 2.0 as a foundation-style OSS cultural sphere, a forkable CC BY framework, and autonomous micro-components under the metaphor **"Git management by shrine unit" (祠単位のGit管理)**. The Manifest explores the technical / World-deployment side of the same idea.

Three proving grounds run in parallel: fictional/game Worlds, real-world systems, and rural/village deployment. The village is not merely a rehearsal for space. Making advanced civilization deployable in a low-density terrestrial settlement is a production use in its own right. Heavy snow, isolation, constrained logistics, stronger closed-loop operation, and eventually off-Earth environments expand the portability envelope from there.

> **Fork the Lab. Deploy a World.**
>
> A civilization that cannot carry its meaning is only life support.

See [Program Issue #47: Portable Civilization](https://github.com/saitoomituru/ZeroRoomLab-manifest/issues/47).

## Life support is not civilization.

If we cannot deploy advanced civilization into a marginal rural village, surviving in space is not a credible civilization architecture.

Technology alone is not enough. Power, water, food, compute, communications, habitat, and fabrication can keep bodies alive, but a collection of life-support systems is not yet a civilization.

Humans also make art, desire and sexuality, stories, rituals, games, families, communities, arguments, reconciliation, religion, philosophy, and metaphysics. They create systems of order and continually reinterpret what their World means. A civilization stack that leaves those things behind on Earth has transported equipment and organisms, not the full conditions from which human Worlds grow.

The difficult cargo is therefore not only mass. **Human order and thought are themselves shaped by the gravity of the World that produced them.** ZeroRoomLab crosses metaphysics, religion, culture, art, sexuality, games, networks, AI, operating systems, fabrication, energy, and rural infrastructure because portability has to reach across those boundaries too.

This does not require one worldview to win. Science, religion, fiction, metaphysics, high culture, low culture, desire, and engineering are not collapsed into one truth register. Nor are they pre-filtered merely by whether an engineer considers them elegant, useful, respectable, or easy to encode. Their claims, authority, evidence, and scope can remain different while the civilization stack preserves the ability to carry, fork, map, refuse, reinterpret, or replace them.

```text
Physical Stack
  -> power / water / food / habitat / fabrication
Information Stack
  -> compute / network / storage / identity / provenance
Meaning Stack
  -> knowledge / culture / art / desire / religion / philosophy / metaphysics / governance
```

A rural village is therefore not a disposable rehearsal for Mars. It is already a production World. Game Worlds and real-world systems run beside it as parallel proving grounds. Snow, isolation, weak logistics, constrained energy, and later more extreme or off-Earth environments expand the portability envelope without turning the village into a mere prerequisite stage.

> **Do not merely transport humans. Deploy the ability for humans to make a World.**
>
> **A civilization that cannot carry its meaning is only life support.**

Funding follows the same non-enclosure rule. The Whitepaper's Patient Capital / Impact Patron model and this repository's Non-Exclusive Seed Steward policy both separate support from exclusive ownership of the upstream commons. GitHub Sponsors can act as a small practical entry point into that support model without becoming equity, repayment, or control.

This repository is the shared development deck for that process.
It stores project intent, workspace maps, claim layers, cultural and technical registers,
protected boundaries, evidence rules, agent handoff routes, and stopping conditions.
It can be loaded into Codex, Claude Code, Gemini CLI, GitHub Copilot, and future agents
before they enter the wider ZeroRoomLab workspace.

ZeroRoomLab calls the ability to preserve goals and relationships that are not yet reducible
to code **poem power**. Code supplies local implementation force. Poem power keeps that force
pointed toward the original purpose without pretending every future branch already exists.

Pull up a chair. Bring a half-dead machine, a strange theory, a translation gripe, a field failure,
a ritual observation, spare compute, food, cash, or the one test rig gathering dust in your garage.
You do not need an institutional badge, one approved worldview, or a polished success story.
Try a branch, bring back the receipt, fork the deck, or replace the ZeroRoomLab loadout with your own.

Engineers, garage hackers, artists, translators, maintainers, shrine and spiritual practitioners,
psychic practitioners, skeptics, operators, donors, and people who can simply say “this did not work
in my world” are all useful collaborators. First-person faith and spiritual experience may enter as
first-person truth; shared measurement enters as shared measurement. Neither side gets to erase the other.

The default asset culture is an open, non-exclusive gift commons. Attribution and lineage are ways to multiply
respect, like stars on a repository, not tokens that let one party own an author, a god, an idea, or every later fork.
Commercial apps, company-local assets, and closed Worlds are supported as narrow downstream scopes. A demon lord may
lock the gates of one castle; that does not turn the open engine, existing commons, unrelated Worlds, or upstream fork
rights into castle property.

When this README says “OSS pirates,” it means lawful independent salvagers: people who read the source and history,
recover abandoned designs, fork the deck, and bring back failure receipts. It is not an invitation to ignore the
conditions attached to a particular asset, venue, provider contract, or jurisdiction.

Start here:

- [探索尊厳・生存保障・制度的Exit（2026-10-18、主宰者個人の条件付き立場）](docs/philosophy/exploration-dignity-survival-exit-2026-10-18.ja.md)
- [Spiritual Engineering and Infoton Engineering](docs/philosophy/spiritual-and-infoton-engineering.ja.md)
- [Baseload collapse and support boundary](docs/philosophy/baseload-collapse-and-support.md) / [日本語](docs/philosophy/baseload-collapse-and-support.ja.md)
- [Heterogeneous-agent deck governance](docs/operations/heterogeneous-agent-deck-governance.ja.md)
- [Workspace boundary register](docs/operations/workspace-boundary-register.ja.md)
- [Machine-readable workspace registry](docs/operations/workspace-registry.json)
- [Development-environment reconstruction](docs/operations/development-environment-reconstruction.ja.md)
- [Japanese-to-en-US pragmatic translation register](docs/operations/coding-ai-japanese-paraphrase-register.ja.md)
- [Myth, purpose, and cross-engineering audit](docs/operations/myth-purpose-cross-engineering-audit.ja.md)
- [Funding and Non-Exclusive Seed Steward policy](FUNDING.md)
- [Gift commons, lineage, and local World extensions](docs/operations/gift-commons-lineage-and-local-world-extension.ja.md)

---

### Current operational status: sneaker-grid 0.1.x; research equipment fully shut down

**2026-10-19 correction — survival, communications, lobbying, and NSFW video distribution have reduced power; all research equipment is shut down.**

After financial distress (「財布ペイン」) led to the seizure of the generation equipment, the operator improvised **sneaker-grid 0.1.x**: an emergency early version of an off-grid power system. LiFePO4 batteries originally prepared for the electric bike 「縄文エンジェル」 are transported by bicycle in portable, jerrycan-scale loads. Vehicle-battery power is repurposed into a reduced household supply, using the vehicle-to-home idea illustrated by Prius/PHV systems. This describes the architecture, not the use of an actual Prius or a production V2H installation.

The household battery bank has **921.6 Wh of nominal storage** (four 12.8 V, 18 Ah LiFePO₄ batteries in parallel, using a 300 W inverter). Usable AC energy and runtime have yet to be measured. Energy transport and replenishment remain dependencies. Available power covers survival, communications, lobbying, and NSFW video distribution in reduced operation. **All research equipment, including the X99/GPU environment, is fully shut down.** Tablet/phone-based documentation and GitHub work do not mean that local research equipment has restarted.

**Survival continuity ≠ research-power recovery.** The earlier 30-day report is corrected with these details: [field report (日本語)](docs/projects/2026-10-15-offgrid-30days-field-report.ja.md).

Support needs remain commercial-power restoration, generation and charging capacity, batteries, conversion and distribution equipment, and the dependable power needed to restart research. The founder's improvised survival supply does not close the infrastructure or funding gap.

[GitHub Sponsors](https://github.com/sponsors/saitoomituru)

---

## Funding without enclosure

ZeroRoomLab is seeking **Non-Exclusive Seed Stewards** who can help move long-term economic responsibility away from the founder, small donors, and a thin regional nonprofit funding base without purchasing exclusive control over the upstream commons.

No profit, repayment, equity, delivery, technical success, exclusivity, official authority, or media exposure is promised by the public policy alone. A real contribution may still become part of the project's provenance on GitHub, the Web, X, YouTube, TikTok, livestreams, films, music videos, or project mythology.

> Fund the conditions. Maybe become lore.

Read [FUNDING.md](FUNDING.md), the [Japanese funding index](docs/funding/README.ja.md), and the [en-US steward policy](docs/funding/non-exclusive-seed-steward.en-US.md).

Apache-2.0 forks, closed SDKs, proprietary platforms, and commercial games remain allowed under their applicable licenses. Claiming official lineage, orthodoxy, canonical compatibility, or lineage-compatible MAGI status is different: the complete reproducible basis of that authority must be open under the project's ShareAlike lineage policy.

---

## Divination mode for projects that are stuck

This repository also preserves a divination framework salvaged from the discontinued SphereOS 3.x and 4.x line.
Those systems lost their original operating path after repeated OpenAI SDK and API sunsets.

The current document-based version can combine FAM terrain scanning with astrology, yin-yang and five-phase analysis,
rokuyō calendar references, market conditions, and a user-supplied random seed. It is intended for reframing a stuck
project, exposing overlooked resource conflicts, and deciding what to observe next. It does not replace testing,
accounting, contracts, safety checks, or the user's own decision.

The previous personality-model and instance-ghost UX has not been rebuilt. The current experience is closer to a
slightly mechanical cat-shaped shrine-maiden robot than a seamless spiritual interface, but it can still perform the
minimum divination workflow.

Read:

- [FAM operation specification](docs/theory/fam-operation.ja.md)
- [FAM divination quick start](docs/theory/fam-divination-quickstart.ja.md)

Astrology and calendar modes require external retrieval. The agent should obtain astronomical data from sources such
as NASA, JAXA, or the National Astronomical Observatory of Japan, derive the chart from the **user's location** and
current time, and retrieve relevant historical or ritual references instead of relying only on model memory.

For tarot, omikuji, hexagram, or other random-draw equivalents, the person being read must provide the random seed.
They may obtain it through their own religious practice or create at least 64 digits with physical TRPG dice or another
person-operated random source. The assistant should not silently generate the seed on the user's behalf.

---

## Who is fusamofu (Mitsuru Saitō)?

Independent engineer and content creator. Goes by "fusamofu" and "Mad Shrine Maiden Scientist."
Self-described "working NEET," operating on a gift-economy model rather than a salary.

Roots include industrial-high-school microcontroller builds, an Apple FileMaker contract role,
Dentsu DTP/server-side work, and a decade running Gōdō Kaisha inferno doing AI R&D from 2011 to 2021.

Now based in an off-grid-leaning farmhouse in Yamagata, with UPS-only power, a private well,
and LiFePO4 backup, shipping edge AI, live production systems, and open hardware solo.

---

## What is ZeroRoomLab?

The lab name means both "starting from zero" and "a counter to the zero-margin modern era."

From one room in a Yamagata farmhouse, ZeroRoomLab runs quantum-adjacent AI research,
distributed livestream production, open hardware, documentation experiments, and agentic-development operations.
No staff, no investors, no conventional infrastructure. Just UPS power, well water, and the will to ship.

> The README opens with the public-facing view. The technical notes below assume readers will inspect the hardware,
> commits, logs, test conditions, and claim boundaries before extending any result. See the
> [communication register policy](docs/operations/technical-communication-register.ja.md).

---

## Support under multi-layer baseload collapse

ZeroRoomLab does not sit on top of a stable household, utility, medical, transport,
or public-finance base. Personal credit capacity, the household wallet, shared infrastructure
in a small aging settlement, water and flood control, forestry, electricity, regional medicine
and rescue, municipal finance, and national fiscal choices can all lose capacity at once.

Because these layers are coupled, support cannot honestly be promised as a linear exchange in
which a fixed amount always becomes one named feature, product, or paper. It may first keep the
weakest layer alive: electricity, food, communications, transport, tools, parts, water systems,
medical or rescue access, experimental equipment, or the time required to publish the record.

That does not make this a vague no-delivery pitch. This is an **advance-scout and first-casualty
repository** for last-mile failures erupting on their own all over the place. We record what got
uncovered, what broke, what survived or was saved, what stayed impossible, and what the next explorer
should carry before entering the same swamp.

Commercial scale is not a truth ruler here. Revenue, sponsor risk, enterprise adoption,
and procurement convention describe the constraints of commercial systems; they do not
automatically define the right defaults for a gift-economy lab, a solo performer, or an
experimental device. We do not owe philosophical neutrality to systems that protect a sponsor's
wallet by sacrificing the performer's life, work, or voice.

Money, equipment, compute, food, field access, translation, testing, and honest failure receipts can
all keep a branch alive. Support does not buy unlimited labor, ownership of the work, or rule over the lab.
Read the full boundary:

- [Baseload Collapse and the Boundary of Support](docs/philosophy/baseload-collapse-and-support.md)
- [日本語：多重底抜けと支援の境界](docs/philosophy/baseload-collapse-and-support.ja.md)

---

## Active projects

### 800-series

A distributed cockpit system that lets the performer take back ownership of their production space.

- **OND800**: Raspberry Pi 5 shooting cockpit with NDI multi-camera and OBS control
- **FAN800**: ESP32 physical-effects funnels for lights, pyro, MIDI, and DMX
- **SAO800**: OBS mothership extension with RTSP-to-NDI bridging, BPM analysis, and AI offload
- **DVE800**: Local-AI editing engine on DaVinci Resolve
- **PSYCHO-Py800MCP**: Instrument MCP for oscilloscopes and logic analyzers

### FAM / SphereOS / Quantaril Cloud

AI architecture for connecting context spaces across cultures and communities.
MCP connects sideways. FAM digs down by saving, verifying, and reusing thought processes.

The legacy SphereOS 3.x / 4.x service and instance-ghost runtime have ended.
SphereOS Atlantis is a separate 0.x architecture lineage under active edge-first redesign.
Its current reproducible form is the manifest, registers, prompt-bound bootstrap, and tool-layer research;
a standalone Atlantis / ASTRO runtime has not yet reached the 1.x binary-integration milestone.

### Laser Machine Rebuild

A five-person rural workshop crew turning rusty scrap into micrometer-class laser-cutter ductwork.
Geometry constraints solve what budget cannot.

---

## Preserved projects

- **[KUMA800](docs/projects/kuma800.ja.md)** — Independent development and this season's operation plan ended on 2026-10-04 after power constraints and parallel progress in FQuery / Sphere changed the resource allocation. Code, tests, provenance boundaries, and unresolved findings are preserved for reuse. Migration and physical acceptance are incomplete. The [case note](note/20261004-1828__KUMA800終了と非線形依存の計画検証.ja.md) records the management lesson: keep local prerequisites separate from fixed project-wide priority queues; select runnable branches from resource events.

## Portable civilization architecture map

この地図はrepositoryの所有関係や完成度を一列へ潰すものではない。**Game / Real / Villageは並行workstream**であり、各componentはWorld / Meaningを特定vendor、device、engineへ焼き付けず持ち運ぶための異なる責務を担当する。

```text
World / Meaning
  ├─ Game World
  ├─ Real-world systems
  └─ Village / rural civilization
          ↓ shared contracts / cross-feed
ReFAM / FAM / FQuery
          ↓
Semantic ABI / IBD
          ↓
SphereOS Atlantis / Manifest
          ↓
Fold NIC / storage / provenance / federation
          ↓
replaceable runtime / presentation / device / physical modules
```

これは完成済み単一runtimeの図ではない。実装済みartifact、仕様策定中component、active research、long-term targetを各repositoryのstatusで確認すること。上位Programは[#47 Portable Civilization](https://github.com/saitoomituru/ZeroRoomLab-manifest/issues/47)で管理する。

製品別の配置・帰還UX・障害境界・商業ディストロ・家電のLAST_ORDER・OpenSourcePITETO実験候補は[Sphere系デプロイユースケース](docs/projects/sphere-deployment-usecases.ja.md)を参照（レビュー候補、実装保証ではない）。

### Capital / social counterpart

技術側のportable civilizationと、既存の**真ニートホワイトペーパー / 縄文文化圏2.0**は同じ設計系譜の別面である。後者はPatient Capital / Impact Patron、CC BYでfork可能な文化圏、マイクロコンポーネント、**祠単位のGit管理**、ラボ・弟子・部落・村という社会・資本側のdeployment modelを扱う。

GitHub Sponsorsは、そのImpact Patron modelへ入る小さな実装可能interfaceとして扱う。支援はupstream commonsの所有権、equity、返済請求、排他的支配を生成しない。

> **GitHub Sponsors is the smallest deployable unit of the Impact Patron model.**

[GitHub Sponsors](https://github.com/sponsors/saitoomituru) · [Funding policy](FUNDING.md)

## Repository map

| Repo | Role |
|---|---|
| [SphereOS-Atlantis](https://github.com/saitoomituru/SphereOS-Atlantis) | World / Meaning OS architecture and deployable development surfaces |
| [fold-nic](https://github.com/saitoomituru/fold-nic) | Identity / World / Capability-aware semantic network boundary |
| [IBD](https://github.com/saitoomituru/IBD) | FAM-native information / database boundary and provenance contracts |
| [FQuery](https://github.com/saitoomituru/FQuery) | World / Meaning query surface; FAM-oriented query and mapping research |
| [OND800](https://github.com/HIPSTAR-IScompany/OND800) | Shooting cockpit |
| [FAN800](https://github.com/HIPSTAR-IScompany/FAN800) | Physical-effects funnels |
| [SAO800](https://github.com/HIPSTAR-IScompany/SAO800) | Livestream mothership extension |
| [DVE800](https://github.com/saitoomituru/DVE800) | Editing engine |
| [PSYCHO-Py800MCP](https://github.com/saitoomituru/PSYCHO-Py800MCP) | Instrument MCP |
| [Sphere-aae](https://github.com/saitoomituru/Sphere-aae) | Edge AI agent engine |
| [SphereASTRO](https://github.com/saitoomituru/SphereASTRO) | GUI and responsibility-boundary layer |
| [commonsATX](https://github.com/saitoomituru/commonsATX) | Open-source laser-cutter frame |

---

## Manifest operating model

This repository keeps three document states plus two explicit runtime-adjacent shelves:

- [note](note): raw notes, drafts, salvage logs, and source material that is not canonical yet
- [docs](docs): normalized documentation for philosophy, theory, projects, and operations
- [note/transfer_plan](note/transfer_plan): staging area for material that may move to another repository after review
- [assets](assets): ZeroRoomLab-specific role, flavor, and presentation files loaded only when explicitly named; local-only assets are not public-manifest defects
- [foldlog](foldlog): MAGI audit and execution receipts; not canonical specification or a persistent OAE runtime

The manifest also bootstraps the public ZeroRoomLab development environment. Workspace membership is a working-context
boundary, not an automatic implementation dependency. Enterprise and third-party workspaces expose only approved public
summaries. Company assets, labor data, medical information, credentials, internal paths, and enterprise agent instructions
are excluded from public reconstruction.

---

## Using this repository as an AI context formatter

Pull this repository into the AI toolchain before starting work. It provides:

1. Bias pre-correction
2. Scope-layer enforcement
3. Hallucination quarantine
4. Workspace and repository boundary resolution
5. Vendor-neutral project governance
6. Handoff logistics for heterogeneous agents

The result is not a smarter model in isolation. It is a better-governed development deck.

### Integration patterns

- Copy or reference `AGENTS.md` from Claude Code, Codex, Gemini CLI, or another coding agent
- Mirror the relevant rules into `.github/copilot-instructions.md` for GitHub Copilot
- Load `workspace-registry.json` and the actual `.code-workspace` descriptor before repository-scoped work
- Read each member repository's local `AGENTS.md` after resolving the workspace
- Do not infer implementation dependencies from neighboring folders or workspace membership

### Try the deck before you change anything

```bash
git clone https://github.com/saitoomituru/ZeroRoomLab-manifest.git
cd ZeroRoomLab-manifest
```

Then hand your PLI-capable agent this:

```text
Read AGENTS.md and README.md. Show me the routes that are AVAILABLE-NOW,
the routes that are RESOURCE-WAIT, and one thing I can try without changing files.
Do not flatten faith, poem, or unfinished branches into engineering claims.
```

If you are testing the Atlantis MAGI profile from a workspace that has both repositories, resolve the current
Atlantis bundle first and explicitly mount `--profile zeroroomlab`. Do not assume a repository scanner exists.
The exact source-resolution contract lives in
[the foldlog instructions](foldlog/AGENTS.md) and
[the ZeroRoomLab assets shelf](assets/README.ja.md).

Useful returns include a failed command, an awkward translation, a different spiritual description,
a machine log, a photo with safe provenance, a proposed adapter, a poem that restores the target,
or a fork that proves this Manifest was never the only valid loadout.
Humor counts as UX too: a good commit joke may carry morale or state, as long as it does not replace the receipt.

---

## Go deeper

| Document | Purpose |
|---|---|
| [AGENTS.md](AGENTS.md) | Root AI operating guidelines |
| [FUNDING.md](FUNDING.md) | Public funding and stewardship entrypoint |
| [docs/funding/README.ja.md](docs/funding/README.ja.md) | Funding and founding-responsibility index |

---

## Project-wide publications and policy proposals

個別の政策提案・日付付き公開報告は研究所の総合紹介より後ろに置き、各Docs／Issueを正本として参照します。提案や進捗を研究所全体の完成状態へ拡大しません。

### Cyber tail-risk and paid repair market / サイバー補償と修復市場の政策提案

**巨大テールは広域で吸収し、民間は免責ではなく改善で競争する。** CVE発見・修正・適用の報酬と、民間の特急復元保証・SE派遣等を結ぶ政策仮説です。日本語正本は[責任・秩序・修復市場](docs/philosophy/cyber-tail-risk-and-repair-market.ja.md)、[en-US](docs/philosophy/cyber-tail-risk-and-repair-market.en-US.md)。対外政策ロビーの未着手課題は[Issue #56](https://github.com/saitoomituru/ZeroRoomLab-manifest/issues/56)に集約。これは制度創設案であり、既存の国家全額補償制度や実装済み保険を主張しません。

### Documentation publication — 2026-10-19

29 Japanese/en-US pairs are now on the Fold, SphereOS, Quantaril, and World documentation main branches. See the [canonical Japanese report](docs/operations/documentation-sites-publication-2026-10-19.ja.md) and [en-US reference manuscript](docs/operations/documentation-sites-publication-2026-10-19.en-US.md). Source retention, implementation ownership, deployment verification, and DOI issuance remain distinct.
