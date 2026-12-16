"""Manifest #25 — /2 候補と /1 移行記録のオフライン検査。採用・変換は行わない。"""
import argparse
import json
from pathlib import Path

V1 = "sphere-version-coordinate/1"
V2 = "sphere-context-os-coordinate/2"
NAMESPACES = ("sphereos", "sphereos-atlantis", "sphereos-alicization")
CONTEXTS = (
    "Development Context", "Purpose Context", "Shared Reality Context",
    "World-Law Context", "Meta-World Context",
)
REQUEST = ["User", "m", "xxx", "n"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(value, expected, name):
    require(isinstance(value, dict) and value.keys() == set(expected),
            f"{name} の項目が不一致。必要な項目は {', '.join(expected)}")


def natural(value, key):
    require(type(value) is int and value >= 0, f"{key} は非負整数が必要")


def check(record):
    fields(record, ("source", "target", "authority", "basis", "runner_core",
                    "request", "receipt"), "検査記録")
    target = record["target"]
    axes = ("user_context_solution_class", "sdk_series", "protocol_kernel_generation")
    fields(target, ("coordinate_system", "generation_namespace", *axes,
                    "mapping_status"), "target")
    require(target["coordinate_system"] == V2, "target は /2 に限定")
    require(target["generation_namespace"] in NAMESPACES, "世代名が未定義")
    for key in axes:
        natural(target[key], key)
    m = target[axes[0]]
    require(m < len(CONTEXTS), "Solution class は 0〜4")
    require(target["mapping_status"] == "candidate"
            and record["authority"] == "user-gate-required", "採用済みの宣言は対象外")
    require(record["request"] == REQUEST, "要求経路が不正")
    require(record["receipt"] == REQUEST[::-1], "応答経路が不正")
    require(isinstance(record["runner_core"], str) and record["runner_core"].strip(),
            "Runner Core が未指定")

    # 移行元から target の値を計算しない。同じ数値でも責務の再同定を要求する。
    source = record["source"]
    if source is not None:
        old_axes = ("presentation", "function", "semantic_kernel")
        fields(source, ("coordinate_system", *old_axes), "source")
        require(source["coordinate_system"] == V1, "source は /1 または null")
        for key in old_axes:
            natural(source[key], key)
    basis = record["basis"]
    fields(basis, ("context", "reference"), "basis")
    require(basis["context"] == CONTEXTS[m], "Solution の責務根拠が不一致")
    require(isinstance(basis["reference"], str) and basis["reference"].strip(),
            "責務を再同定した出典が必要")


def unique_fields(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "JSON の項目が重複")
    return obj


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    args = parser.parse_args()
    try:
        check(json.loads(args.record.read_text(encoding="utf-8"), object_pairs_hook=unique_fields))
    except (ValueError, OSError) as error:
        parser.exit(1, f"INVALID: {error}\n")
    print("VALID CANDIDATE / USER GATE REQUIRED")
