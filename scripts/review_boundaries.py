"""表示・支援・ロールの混同を検出する合成例。外部操作も権限発行も行わない。"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Registration:
    departed: bool
    role_visible: bool
    successor_reachable: bool
    old_contract: str
    old_change_requested: bool
    vendor_result: str
    counsel_cost: int | None
    funds: int


def review_registration(case):
    """#87 の旧代理権を確認できない範囲に限定。各欄を独立に返す。"""
    if case.old_contract not in ("expired", "unknown", "active"):
        raise ValueError("旧契約の状態が不正")
    if case.vendor_result not in ("allowed", "denied", "pending"):
        raise ValueError("審査結果が不正")
    if case.funds < 0 or (case.counsel_cost is not None and case.counsel_cost < 0):
        raise ValueError("金額が負")
    return {
        "role": "STALE" if case.departed and case.role_visible else "UNVERIFIED",
        "old_contract": case.old_contract,
        "old_assets": "ISOLATE",
        "last_order": "REQUIRE_AUTHORITY_EVIDENCE" if case.old_change_requested else None,
        "handoff": "REVIEW" if case.successor_reachable else "NEUTRAL_REVIEW",
        "funding": ("RESOURCE_WAIT" if case.counsel_cost is not None
                    and case.counsel_cost > case.funds else "NO_COST_BLOCK_OBSERVED"),
        "personal": {"allowed": "SEPARATE_SCOPE", "pending": "SUPPORT_PENDING",
                     "denied": "APPEAL_OR_LOCAL_ONLY"}[case.vendor_result],
    }


@dataclass(frozen=True)
class Message:
    key: str
    code: str
    parameters: tuple[str, ...]


@dataclass(frozen=True)
class KamiiCard:
    expression_class: str
    display_name: str
    canonical_equivalence: bool = False
    lineage: tuple[tuple[str, str], ...] = ()
    maintainer: str = ""
    review: str = ""
    unknowns: tuple[str, ...] = ()
    message: Message | None = None


def review_card(card, original, current_revision):
    """#30 の固有名一件の表示検査。一般文章の翻訳品質は判定しない。"""
    if card.expression_class in ("WORLD_FLAVOR_INTERPRETATION", "AGENT_USERLAND_SPEECH"):
        if card.canonical_equivalence is not False or card.message is not None:
            raise ValueError("会話・翻案を公式名や機械応答に昇格できない")
        return "NON_CANONICAL"
    if card.expression_class != "SYSTEM_PRESENTATION" or len(card.lineage) != 2:
        raise ValueError("日本語からの直接派生が必要")
    (source, revision), (target, target_revision) = card.lineage
    if source != "ja" or target == "ja" or not all(
            s.strip() for s in (revision, target, target_revision, current_revision, card.maintainer)):
        raise ValueError("出典・対象・担当が不正")
    if card.review not in ("pending", "reviewed"):
        raise ValueError("審査状態が不正")
    if card.message != original or not original.key.startswith("KAMII_"):
        raise ValueError("機械応答が変化")
    if card.display_name != "Kamii" or card.canonical_equivalence is not True:
        raise ValueError("公式の製品名と不一致")
    return "CURRENT" if revision == current_revision else "STALE"
