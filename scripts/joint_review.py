"""#36 #45 #46 #80 の有限例。外部I/Oのない検証モデルであり実行系ではない。"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Reference:
    fold: str
    module: str
    revision: str
    node: str


def resolve(origin, target, query, catalog, transitions):
    """catalog は参照先ごとの検証済み能力。名前の類似度は入力に使わない。"""
    if origin not in catalog or target not in catalog:
        return "UNKNOWN"
    if origin.fold != target.fold and (origin, target) not in transitions:
        return "BLOCKED"
    required = {"objective": "fact", "subjective": "semantic"}.get(query)
    if not required or required not in catalog[target]:
        return "UNKNOWN"
    return "CANDIDATE"


def cluster(events):
    """観測と候補別の判断を分離し、相反する出典も消さない。"""
    observations, evidence = [], {}
    for source, subject, result in events:
        if not source or not subject:
            raise ValueError("出典と対象が必要")
        if result == "observed":
            observations.append((source, subject))
        elif result in ("unknown", "supported", "rejected"):
            evidence.setdefault(subject, []).append((source, result))
        else:
            raise ValueError("未定義の判断")
    states = {}
    for subject, records in evidence.items():
        known = {result for _, result in records} - {"unknown"}
        if len(known) > 1:
            states[subject] = "conflict"
        else:
            states[subject] = next(iter(known), "unknown")
    return observations, evidence, states


def review_route(*, request, limit, authority, reference, completed=()):
    """一経路の模擬応答。代替案にも個別の許可が要る。"""
    reasons = []
    if type(request) is not int or type(limit) is not int:
        reasons.append("UNKNOWN")
    elif request > limit:
        reasons.append("LAST_ORDER")
    if authority is not True:
        reasons.append("NO_AUTHORITY")
    if reference != "CANDIDATE":
        reasons.append("UNRESOLVED")
    return {"requested": request, "limit": limit, "completed": tuple(completed),
            "reasons": reasons, "status": "STOP" if reasons else "PLAN_ONLY"}


def assess_chips(product, crispy, safety):
    """目的と食品安全の独立した模擬評価。味覚の空欄を成功にしない。"""
    if product is None:
        goal = "UNKNOWN"
    elif product != "chips":
        goal = "FAIL"
    elif crispy is None:
        goal = "UNKNOWN"
    else:
        goal = "PASS" if crispy is True else "FAIL"
    return goal, safety
