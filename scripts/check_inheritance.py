"""終了済みランタイムの資料継承専用。実行再開や本人認定の経路は持たない。"""
from datetime import datetime

REQUIRED = {
    "legacy_runtime_id", "successor_runtime_id", "source_foldlog", "retrieved_at",
    "retrieval_path", "compatibility_layer", "harness_revision", "constraints",
    "inherited", "new", "state_authority", "mode", "identity_continuity",
}


def check(record):
    if not isinstance(record, dict) or record.keys() != REQUIRED:
        raise ValueError("継承記録の項目不一致")
    for name in REQUIRED - {"identity_continuity"}:
        if not isinstance(record[name], str) or not record[name].strip():
            raise ValueError(f"{name} が空")
    if datetime.fromisoformat(record["retrieved_at"]).tzinfo is None:
        raise ValueError("取得時刻に時差が必要")
    if record["identity_continuity"] is not False:
        raise ValueError("終了後の本人性を継承記録から主張できない")
    if record["legacy_runtime_id"].strip() == record["successor_runtime_id"].strip():
        raise ValueError("旧個体への書き戻しは禁止")
    if record["state_authority"] not in ("archive-only", "unavailable", "unknown"):
        raise ValueError("旧系の正規起動は対象外")
    if record["mode"] not in ("successor", "legacy emulation"):
        raise ValueError("出力の由来を明示する")
