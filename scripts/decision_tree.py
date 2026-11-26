#!/usr/bin/env python3
"""Deterministic state machine and validator for the Brand Alchemy decision tree."""

from __future__ import annotations

import argparse
import json
import re
import sys
from copy import deepcopy
from pathlib import Path
from typing import Any


VERSION = 1

MODES = ("new_brand", "repositioning")
REPOSITIONING_BRANCHES = {
    "benchmarking_convergence": {
        "code": "B1",
        "label": "Benchmarking convergence (sea of sameness)",
        "priority_nodes": ["question_gate", "reverse_benchmark_gate"],
    },
    "efficiency_bleed": {
        "code": "B2",
        "label": "Efficiency bleed (option-to-obligation friction)",
        "priority_nodes": ["friction_availability_gate"],
    },
    "trapped_equity": {
        "code": "B3",
        "label": "Trapped equity (hero-SKU or dated-trend hostage)",
        "priority_nodes": ["mental_space_gate", "naming_assets_gate", "value_distribution_gate"],
    },
    "price_commoditization": {
        "code": "B4",
        "label": "Price-war commoditization",
        "priority_nodes": ["question_gate", "value_distribution_gate"],
    },
}

REFRAMING_MOVES = (
    "shift_moment",
    "felt_experience",
    "invert_flaw_to_proof",
    "opposite_rule",
)
GAP_BRANCHES = ("neglect_gap", "cultural_incapability", "maintenance_gap")
NAMING_DECISIONS = ("keep_name", "create_or_rename")
NAMING_ROUTES = (
    "action_cta",
    "unasked_question",
    "category_inversion",
    "concrete_anchor",
)

NODE_PLAN = [
    {"id": "question_gate", "number": 1, "title": "Rewrite the Question"},
    {"id": "reverse_benchmark_gate", "number": 2, "title": "Reverse Benchmarking"},
    {"id": "friction_availability_gate", "number": 3, "title": "Friction & Contextual Availability"},
    {"id": "mental_space_gate", "number": 4, "title": "Mental Space & Availability"},
    {"id": "naming_assets_gate", "number": 5, "title": "Naming & Distinctive Brand Assets"},
    {"id": "value_distribution_gate", "number": 6, "title": "Value Architecture & Distribution"},
    {"id": "darwinian_stress_test", "number": 7, "title": "Darwinian Stress-Test"},
]

PLACEHOLDER_NAMES = {"pending", "tbd", "untitled", "none", "n/a", ""}
SURVEY_PATTERNS = (
    r"\bsurvey\b",
    r"\bfocus\s+group\b",
    r"\bquestionnaire\b",
    r"\bask\s+(?:people|users|customers)\s+if\s+they\s+(?:like|would)\b",
)


class DecisionTreeError(ValueError):
    """Raised when a session state or node answer fails a Brand Alchemy gate."""


def read_json(source: str) -> Any:
    try:
        raw = sys.stdin.read() if source == "-" else Path(source).read_text(encoding="utf-8")
        return json.loads(raw)
    except OSError as exc:
        raise DecisionTreeError(f"could not read {source}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise DecisionTreeError(f"invalid JSON from {source}: {exc}") from exc


def nonempty_str(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise DecisionTreeError(f"{label} must be a non-empty string")
    return value.strip()


def require_bool(value: Any, label: str) -> bool:
    if not isinstance(value, bool):
        raise DecisionTreeError(f"{label} must be a boolean")
    return value


def require_enum(value: Any, allowed: tuple[str, ...] | set[str], label: str) -> str:
    text = nonempty_str(value, label)
    if text not in allowed:
        opts = ", ".join(sorted(allowed))
        raise DecisionTreeError(f"{label} must be one of: {opts}")
    return text


def require_str_list(
    value: Any,
    label: str,
    *,
    min_items: int = 1,
    max_items: int | None = None,
    unique: bool = True,
) -> list[str]:
    if not isinstance(value, list):
        raise DecisionTreeError(f"{label} must be a list of strings")
    cleaned = [nonempty_str(item, f"{label}[{i}]") for i, item in enumerate(value)]
    if len(cleaned) < min_items:
        raise DecisionTreeError(f"{label} requires at least {min_items} item(s)")
    if max_items is not None and len(cleaned) > max_items:
        raise DecisionTreeError(f"{label} allows at most {max_items} item(s)")
    if unique:
        seen: set[str] = set()
        for item in cleaned:
            key = normalized(item)
            if key in seen:
                raise DecisionTreeError(f"{label} contains duplicate entry: {item}")
            seen.add(key)
    return cleaned


def normalized(text: str) -> str:
    return " ".join(re.findall(r"[a-z0-9]+", text.lower()))


def word_count(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9']+", text))


def token_jaccard(left: str, right: str) -> float:
    a = set(normalized(left).split())
    b = set(normalized(right).split())
    union = a | b
    return len(a & b) / len(union) if union else 1.0


def looks_like_era_trend(name: str) -> str | None:
    stripped = name.strip()
    if re.match(r"^i[A-Z][a-zA-Z0-9]+$", stripped):
        return "uses dated 'i-Whatever' prefix trend"
    if re.search(r"(ify|ly)$", stripped, re.IGNORECASE) and " " not in stripped and len(stripped) > 4:
        return "uses dated '-ify' or '-ly' startup naming fad"
    return None


def start_session(config: Any) -> dict[str, Any]:
    if not isinstance(config, dict):
        raise DecisionTreeError("start input must be a JSON object")

    mode = require_enum(config.get("mode"), MODES, "mode")
    brand_name = nonempty_str(config.get("brand_name"), "brand_name")
    category = nonempty_str(config.get("category"), "category")
    offer_reality = nonempty_str(config.get("offer_reality"), "offer_reality")
    buyer_context = nonempty_str(config.get("buyer_context"), "buyer_context")
    constraints = require_str_list(config.get("constraints"), "constraints", min_items=1)
    existing_proof = require_str_list(config.get("existing_proof"), "existing_proof", min_items=1)
    assumptions = (
        require_str_list(config["assumptions"], "assumptions", min_items=0)
        if "assumptions" in config and config["assumptions"] is not None
        else []
    )

    reality_lock: dict[str, Any] = {
        "mode": mode,
        "path": "Path A: New brand (greenfield)" if mode == "new_brand" else "Path B: Repositioning (brownfield)",
        "brand_name": brand_name,
        "category": category,
        "offer_reality": offer_reality,
        "buyer_context": buyer_context,
        "constraints": constraints,
        "existing_proof": existing_proof,
        "assumptions": assumptions,
    }

    if mode == "repositioning":
        branch = require_enum(
            config.get("repositioning_branch"),
            tuple(REPOSITIONING_BRANCHES.keys()),
            "repositioning_branch",
        )
        protected_assets = require_str_list(
            config.get("protected_assets"),
            "protected_assets",
            min_items=1,
        )
        branch_meta = REPOSITIONING_BRANCHES[branch]
        reality_lock["repositioning_branch"] = branch
        reality_lock["repositioning_code"] = branch_meta["code"]
        reality_lock["repositioning_label"] = branch_meta["label"]
        reality_lock["protected_assets"] = protected_assets
        priority_nodes = list(branch_meta["priority_nodes"])
    else:
        priority_nodes = ["question_gate", "reverse_benchmark_gate", "mental_space_gate"]

    return {
        "version": VERSION,
        "reality_lock": reality_lock,
        "priority_nodes": priority_nodes,
        "node_plan": deepcopy(NODE_PLAN),
        "completed": {},
        "branches_taken": [reality_lock["path"]]
        + (
            [f"{reality_lock['repositioning_code']}: {reality_lock['repositioning_label']}"]
            if mode == "repositioning"
            else []
        ),
        "next_node": deepcopy(NODE_PLAN[0]),
    }


def validate_state(state: Any) -> dict[str, Any]:
    if not isinstance(state, dict) or state.get("version") != VERSION:
        raise DecisionTreeError(f"state must be an object using version {VERSION}")
    lock = state.get("reality_lock")
    if not isinstance(lock, dict) or lock.get("mode") not in MODES:
        raise DecisionTreeError("state reality_lock is missing or invalid")
    completed = state.get("completed")
    if not isinstance(completed, dict):
        raise DecisionTreeError("state completed must be an object")

    expected_next = None
    for node in NODE_PLAN:
        if node["id"] not in completed:
            expected_next = node
            break
    if state.get("next_node") != expected_next:
        raise DecisionTreeError("state next_node does not match completed nodes")
    return state


def validate_node_1(answer: dict[str, Any]) -> tuple[dict[str, Any], str]:
    default_q = nonempty_str(answer.get("default_question"), "default_question")
    rewritten_q = nonempty_str(answer.get("rewritten_question"), "rewritten_question")
    if token_jaccard(default_q, rewritten_q) >= 0.80:
        raise DecisionTreeError(
            "rewritten_question is too similar to default_question; rewrite the question instead of polishing it"
        )
    move = require_enum(answer.get("reframing_move"), REFRAMING_MOVES, "reframing_move")
    forced_change = nonempty_str(answer.get("forced_change"), "forced_change")
    cleaned = {
        "default_question": default_q,
        "rewritten_question": rewritten_q,
        "reframing_move": move,
        "forced_change": forced_change,
    }
    return cleaned, f"Node 1: rewrote question via {move}"


def validate_node_2(answer: dict[str, Any]) -> tuple[dict[str, Any], str]:
    benchmarks = require_str_list(answer.get("industry_benchmarks"), "industry_benchmarks", min_items=3)
    gap_branch = require_enum(answer.get("gap_branch"), GAP_BRANCHES, "gap_branch")
    owned_gap = nonempty_str(answer.get("owned_gap"), "owned_gap")
    refused = require_str_list(answer.get("refused_metrics"), "refused_metrics", min_items=3)
    cleaned = {
        "industry_benchmarks": benchmarks,
        "gap_branch": gap_branch,
        "owned_gap": owned_gap,
        "refused_metrics": refused,
    }
    return cleaned, f"Node 2: reverse-benchmarked via {gap_branch} (refusing {len(refused)} industry metrics)"


def validate_node_3(answer: dict[str, Any]) -> tuple[dict[str, Any], str]:
    friction = nonempty_str(answer.get("washbasin_friction"), "washbasin_friction")
    redesign = nonempty_str(answer.get("tap_to_solve_redesign"), "tap_to_solve_redesign")
    became_obligation = require_bool(answer.get("option_became_obligation"), "option_became_obligation")
    contexts = require_str_list(answer.get("buying_contexts"), "buying_contexts", min_items=2)

    cleaned: dict[str, Any] = {
        "washbasin_friction": friction,
        "tap_to_solve_redesign": redesign,
        "option_became_obligation": became_obligation,
        "buying_contexts": contexts,
    }
    if became_obligation:
        cleaned["restored_channel"] = nonempty_str(
            answer.get("restored_channel"),
            "restored_channel (required when option_became_obligation is true)",
        )
        branch = "Node 3: restored contextual channel after option-to-obligation trap"
    else:
        if answer.get("restored_channel"):
            cleaned["restored_channel"] = nonempty_str(answer.get("restored_channel"), "restored_channel")
        branch = "Node 3: multi-context access verified, removed non-price friction"
    return cleaned, branch


def validate_node_4(answer: dict[str, Any]) -> tuple[dict[str, Any], str]:
    ceps = require_str_list(answer.get("category_entry_points"), "category_entry_points", min_items=2, max_items=4)
    can_diff = require_bool(answer.get("can_sustain_functional_diff"), "can_sustain_functional_diff")
    sign = nonempty_str(answer.get("one_line_sign"), "one_line_sign")
    words = word_count(sign)
    if words > 20:
        raise DecisionTreeError(
            f"one_line_sign has {words} words; Call Ron / Brunch Sign must be 20 words or fewer"
        )
    strategy_branch = (
        "differentiation_plus_distinctiveness" if can_diff else "distinctiveness_first"
    )
    cleaned = {
        "category_entry_points": ceps,
        "can_sustain_functional_diff": can_diff,
        "strategy_branch": strategy_branch,
        "one_line_sign": sign,
        "sign_word_count": words,
    }
    return cleaned, f"Node 4: routed to {strategy_branch} ({len(ceps)} CEPs)"


def validate_node_5(answer: dict[str, Any], state: dict[str, Any]) -> tuple[dict[str, Any], str]:
    decision = require_enum(answer.get("naming_decision"), NAMING_DECISIONS, "naming_decision")
    anti_trend = require_bool(answer.get("anti_trend_check"), "anti_trend_check")
    if not anti_trend:
        raise DecisionTreeError("anti_trend_check must be true; reject era-hostage naming trends before proceeding")

    raw_dbas = answer.get("distinctive_brand_assets")
    if not isinstance(raw_dbas, list) or not (2 <= len(raw_dbas) <= 3):
        raise DecisionTreeError("distinctive_brand_assets must contain 2 or 3 asset objects")
    dbas: list[dict[str, str]] = []
    for i, item in enumerate(raw_dbas):
        if not isinstance(item, dict):
            raise DecisionTreeError(f"distinctive_brand_assets[{i}] must be an object with type and cue")
        dbas.append(
            {
                "type": nonempty_str(item.get("type"), f"distinctive_brand_assets[{i}].type"),
                "cue": nonempty_str(item.get("cue"), f"distinctive_brand_assets[{i}].cue"),
            }
        )

    cleaned: dict[str, Any] = {
        "naming_decision": decision,
        "anti_trend_check": anti_trend,
        "distinctive_brand_assets": dbas,
    }

    lock = state["reality_lock"]
    if decision == "keep_name":
        if lock["mode"] == "new_brand" and lock["brand_name"].strip().lower() in PLACEHOLDER_NAMES:
            raise DecisionTreeError("cannot choose keep_name on a new_brand with a placeholder brand_name")
        cleaned["chosen_name"] = lock["brand_name"]
        cleaned["keep_rationale"] = nonempty_str(answer.get("keep_rationale"), "keep_rationale")
        branch = f"Node 5: kept existing name '{cleaned['chosen_name']}' and locked {len(dbas)} DBAs"
    else:
        route = require_enum(answer.get("naming_route"), NAMING_ROUTES, "naming_route")
        chosen_name = nonempty_str(answer.get("chosen_name"), "chosen_name")
        medium_check = nonempty_str(answer.get("medium_check"), "medium_check")
        warning = looks_like_era_trend(chosen_name)
        if warning and not answer.get("override_era_warning"):
            raise DecisionTreeError(
                f"chosen_name '{chosen_name}' {warning}; choose a timeless name or set override_era_warning=true with override_reason"
            )
        cleaned["naming_route"] = route
        cleaned["chosen_name"] = chosen_name
        cleaned["medium_check"] = medium_check
        if warning:
            cleaned["override_era_warning"] = True
            cleaned["override_reason"] = nonempty_str(answer.get("override_reason"), "override_reason")
        branch = f"Node 5: named '{chosen_name}' via {route} with {len(dbas)} DBAs"

    return cleaned, branch


def validate_node_6(answer: dict[str, Any]) -> tuple[dict[str, Any], str]:
    symbiotic = require_bool(answer.get("shared_capacity_mixed_needs"), "shared_capacity_mixed_needs")
    niche_weird = require_bool(answer.get("niche_weird_insight"), "niche_weird_insight")
    launch_plan = nonempty_str(answer.get("launch_channel_plan"), "launch_channel_plan")

    cleaned: dict[str, Any] = {
        "shared_capacity_mixed_needs": symbiotic,
        "tier_branch": "symbiotic_tiers" if symbiotic else "scarcity_and_longevity",
        "niche_weird_insight": niche_weird,
        "distribution_branch": "niche_first" if niche_weird else "broad_availability",
        "launch_channel_plan": launch_plan,
    }

    if symbiotic:
        raw_tiers = answer.get("tiers")
        if not isinstance(raw_tiers, list) or len(raw_tiers) < 2:
            raise DecisionTreeError("symbiotic_tiers requires at least 2 tier objects")
        tiers: list[dict[str, str]] = []
        for i, tier in enumerate(raw_tiers):
            if not isinstance(tier, dict):
                raise DecisionTreeError(f"tiers[{i}] must be an object")
            tiers.append(
                {
                    "name": nonempty_str(tier.get("name"), f"tiers[{i}].name"),
                    "buyer_preoccupation": nonempty_str(
                        tier.get("buyer_preoccupation"), f"tiers[{i}].buyer_preoccupation"
                    ),
                    "competitive_set": nonempty_str(tier.get("competitive_set"), f"tiers[{i}].competitive_set"),
                    "cross_subsidy_role": nonempty_str(
                        tier.get("cross_subsidy_role"), f"tiers[{i}].cross_subsidy_role"
                    ),
                }
            )
        cleaned["tiers"] = tiers
    else:
        cleaned["single_sku_guardrail"] = nonempty_str(
            answer.get("single_sku_guardrail"), "single_sku_guardrail"
        )
        cleaned["availability_psychology"] = nonempty_str(
            answer.get("availability_psychology"), "availability_psychology"
        )
        cleaned["positive_externality"] = nonempty_str(
            answer.get("positive_externality"), "positive_externality"
        )

    branch = f"Node 6: {cleaned['tier_branch']} + {cleaned['distribution_branch']}"
    return cleaned, branch


def validate_node_7(answer: dict[str, Any]) -> tuple[dict[str, Any], str]:
    galapagos_category = nonempty_str(answer.get("galapagos_category"), "galapagos_category")
    borrowed_mechanism = nonempty_str(answer.get("borrowed_mechanism"), "borrowed_mechanism")
    spreadsheet_discomfort = nonempty_str(answer.get("spreadsheet_discomfort"), "spreadsheet_discomfort")
    logo_swap_passed = require_bool(answer.get("logo_swap_passed"), "logo_swap_passed")
    if not logo_swap_passed:
        raise DecisionTreeError(
            "logo_swap_passed is false: if your top competitor can wear this positioning, loop back to Node 1 or Node 2"
        )

    raw_exps = answer.get("experiments")
    if not isinstance(raw_exps, list) or not (2 <= len(raw_exps) <= 3):
        raise DecisionTreeError("experiments must contain 2 or 3 real-world behavioral experiments")
    experiments: list[dict[str, str]] = []
    for i, exp in enumerate(raw_exps):
        if not isinstance(exp, dict):
            raise DecisionTreeError(f"experiments[{i}] must be an object")
        hypothesis = nonempty_str(exp.get("hypothesis"), f"experiments[{i}].hypothesis")
        action = nonempty_str(exp.get("action"), f"experiments[{i}].action")
        metric = nonempty_str(exp.get("observable_metric"), f"experiments[{i}].observable_metric")
        threshold = nonempty_str(exp.get("pass_threshold"), f"experiments[{i}].pass_threshold")
        combined = f"{action} {metric}".lower()
        for pat in SURVEY_PATTERNS:
            if re.search(pat, combined):
                raise DecisionTreeError(
                    f"experiments[{i}] relies on survey/focus-group opinion ('{metric}'); use observable buyer behavior instead"
                )
        experiments.append(
            {
                "hypothesis": hypothesis,
                "action": action,
                "observable_metric": metric,
                "pass_threshold": threshold,
            }
        )

    cleaned = {
        "galapagos_category": galapagos_category,
        "borrowed_mechanism": borrowed_mechanism,
        "spreadsheet_discomfort": spreadsheet_discomfort,
        "logo_swap_passed": True,
        "experiments": experiments,
    }
    return cleaned, f"Node 7: passed Darwinian stress-test ({len(experiments)} behavioral experiments)"


def advance_session(payload: Any) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise DecisionTreeError("advance input must be an object containing state and answer")
    state = deepcopy(validate_state(payload.get("state")))
    next_node = state.get("next_node")
    if next_node is None:
        raise DecisionTreeError("all decision-tree nodes are already complete")
    answer = payload.get("answer")
    if not isinstance(answer, dict):
        raise DecisionTreeError("advance input answer must be an object")

    node_id = next_node["id"]
    if node_id == "question_gate":
        cleaned, branch_note = validate_node_1(answer)
    elif node_id == "reverse_benchmark_gate":
        cleaned, branch_note = validate_node_2(answer)
    elif node_id == "friction_availability_gate":
        cleaned, branch_note = validate_node_3(answer)
    elif node_id == "mental_space_gate":
        cleaned, branch_note = validate_node_4(answer)
    elif node_id == "naming_assets_gate":
        cleaned, branch_note = validate_node_5(answer, state)
    elif node_id == "value_distribution_gate":
        cleaned, branch_note = validate_node_6(answer)
    elif node_id == "darwinian_stress_test":
        cleaned, branch_note = validate_node_7(answer)
    else:
        raise DecisionTreeError(f"unknown node id: {node_id}")

    state["completed"][node_id] = cleaned
    state["branches_taken"].append(branch_note)

    next_index = len(state["completed"])
    state["next_node"] = deepcopy(NODE_PLAN[next_index]) if next_index < len(NODE_PLAN) else None
    return state


def finalize_session(state: Any) -> dict[str, Any]:
    state = validate_state(deepcopy(state))
    if state.get("next_node") is not None:
        missing = [n["id"] for n in NODE_PLAN if n["id"] not in state["completed"]]
        raise DecisionTreeError(f"cannot finalize until all nodes are complete; missing: {', '.join(missing)}")

    comp = state["completed"]
    lock = state["reality_lock"]
    final_name = comp["naming_assets_gate"]["chosen_name"]

    return {
        "brand_alchemy_blueprint": {
            "version": VERSION,
            "brand_name": final_name,
            "reality_lock": lock,
            "priority_nodes": state["priority_nodes"],
            "branches_taken": state["branches_taken"],
            "nodes": comp,
        }
    }


def render_markdown(blueprint_wrapper: dict[str, Any]) -> str:
    bp = blueprint_wrapper["brand_alchemy_blueprint"]
    lock = bp["reality_lock"]
    n1 = bp["nodes"]["question_gate"]
    n2 = bp["nodes"]["reverse_benchmark_gate"]
    n3 = bp["nodes"]["friction_availability_gate"]
    n4 = bp["nodes"]["mental_space_gate"]
    n5 = bp["nodes"]["naming_assets_gate"]
    n6 = bp["nodes"]["value_distribution_gate"]
    n7 = bp["nodes"]["darwinian_stress_test"]

    lines: list[str] = [
        f"# Brand Alchemy Blueprint: {bp['brand_name']}",
        "",
        "## 1. Reality lock and route taken",
        f"- **Route:** {lock['path']}",
    ]
    if lock["mode"] == "repositioning":
        lines.append(f"- **Primary bottleneck:** {lock['repositioning_code']} ({lock['repositioning_label']})")
        lines.append(f"- **Protected Distinctive Brand Assets:** {', '.join(lock['protected_assets'])}")
    lines.extend(
        [
            f"- **Category:** {lock['category']}",
            f"- **Offer reality:** {lock['offer_reality']}",
            f"- **Buyer context:** {lock['buyer_context']}",
            f"- **Constraints:** {'; '.join(lock['constraints'])}",
            f"- **Existing proof:** {'; '.join(lock['existing_proof'])}",
            f"- **Priority nodes:** {', '.join(bp['priority_nodes'])}",
        ]
    )
    if lock.get("assumptions"):
        lines.append("- **Assumptions to verify:**")
        for a in lock["assumptions"]:
            lines.append(f"  - `[ASSUMPTION TO VERIFY]` {a}")

    lines.extend(
        [
            "",
            "## 2. Rewritten question",
            f"- **Default category question:** {n1['default_question']}",
            f"- **Rewritten question:** {n1['rewritten_question']}",
            f"- **Reframing move:** `{n1['reframing_move']}`",
            f"- **Operational change forced:** {n1['forced_change']}",
            "",
            "## 3. Reverse benchmark and refusal list",
            f"- **Gap route:** `{n2['gap_branch']}`",
            f"- **Owned blind spot:** {n2['owned_gap']}",
            "- **Industry benchmarks observed:** " + ", ".join(n2["industry_benchmarks"]),
            "- **Benchmarks we deliberately refuse to chase:**",
        ]
    )
    for m in n2["refused_metrics"]:
        lines.append(f"  - {m}")

    lines.extend(
        [
            "",
            "## 4. Friction and contextual availability plan",
            f"- **Cracked washbasin friction (#1 non-price blocker):** {n3['washbasin_friction']}",
            f"- **Tap-to-solve redesign:** {n3['tap_to_solve_redesign']}",
            f"- **Option-to-obligation trap detected:** {'Yes' if n3['option_became_obligation'] else 'No'}",
        ]
    )
    if n3.get("restored_channel"):
        lines.append(f"- **Restored channel/option:** {n3['restored_channel']}")
    lines.append("- **Buying contexts supported:**")
    for ctx in n3["buying_contexts"]:
        lines.append(f"  - {ctx}")

    lines.extend(
        [
            "",
            "## 5. Mental space and one-line sign",
            f"- **Routing call:** `{n4['strategy_branch']}`",
            f"- **Call Ron / Brunch Sign ({n4['sign_word_count']} words):** \"{n4['one_line_sign']}\"",
            "- **Category Entry Points (CEPs):**",
        ]
    )
    for cep in n4["category_entry_points"]:
        lines.append(f"  - {cep}")

    lines.extend(
        [
            "",
            "## 6. Name and Distinctive Brand Assets",
            f"- **Verdict:** `{n5['naming_decision']}` -> **{n5['chosen_name']}**",
        ]
    )
    if n5["naming_decision"] == "keep_name":
        lines.append(f"- **Keep rationale:** {n5['keep_rationale']}")
    else:
        lines.append(f"- **Naming route:** `{n5['naming_route']}`")
        lines.append(f"- **Medium check:** {n5['medium_check']}")
    lines.append("- **Locked Distinctive Brand Assets:**")
    for dba in n5["distinctive_brand_assets"]:
        lines.append(f"  - **{dba['type']}:** {dba['cue']}")

    lines.extend(
        [
            "",
            "## 7. Value architecture and distribution",
            f"- **Tier model:** `{n6['tier_branch']}`",
        ]
    )
    if n6["tier_branch"] == "symbiotic_tiers":
        lines.append("")
        lines.append("| Tier | Buyer preoccupation | Real competitive set | Cross-subsidy role |")
        lines.append("|---|---|---|---|")
        for t in n6["tiers"]:
            lines.append(
                f"| {t['name']} | {t['buyer_preoccupation']} | {t['competitive_set']} | {t['cross_subsidy_role']} |"
            )
        lines.append("")
    else:
        lines.append(f"- **Single-SKU guardrail:** {n6['single_sku_guardrail']}")
        lines.append(f"- **Availability psychology:** {n6['availability_psychology']}")
        lines.append(f"- **Positive externality:** {n6['positive_externality']}")
    lines.extend(
        [
            f"- **Distribution route:** `{n6['distribution_branch']}`",
            f"- **Launch channel plan:** {n6['launch_channel_plan']}",
            "",
            "## 8. Darwinian stress-test and behavioral experiments",
            f"- **Galapagos category:** {n7['galapagos_category']}",
            f"- **Borrowed mechanism:** {n7['borrowed_mechanism']}",
            f"- **Spreadsheet discomfort check:** {n7['spreadsheet_discomfort']}",
            "- **Logo-swap test:** Passed",
            "- **Real-world behavioral experiments:**",
        ]
    )
    for i, exp in enumerate(n7["experiments"], start=1):
        lines.append(
            f"  {i}. **Hypothesis:** {exp['hypothesis']} | **Action:** {exp['action']} | **Metric:** {exp['observable_metric']} | **Pass:** {exp['pass_threshold']}"
        )

    lines.extend(["", "## Decision path summary"])
    for step in bp["branches_taken"]:
        lines.append(f"- {step}")

    return "\n".join(lines) + "\n"


def describe_schema() -> dict[str, Any]:
    return {
        "version": VERSION,
        "start_fields": {
            "required": [
                "mode (new_brand | repositioning)",
                "brand_name",
                "category",
                "offer_reality",
                "buyer_context",
                "constraints (list>=1)",
                "existing_proof (list>=1)",
            ],
            "repositioning_required": [
                f"repositioning_branch ({' | '.join(REPOSITIONING_BRANCHES.keys())})",
                "protected_assets (list>=1)",
            ],
            "optional": ["assumptions (list)"],
        },
        "nodes": {
            "question_gate": {
                "fields": ["default_question", "rewritten_question", "reframing_move", "forced_change"],
                "reframing_move": list(REFRAMING_MOVES),
            },
            "reverse_benchmark_gate": {
                "fields": ["industry_benchmarks (list>=3)", "gap_branch", "owned_gap", "refused_metrics (list>=3)"],
                "gap_branch": list(GAP_BRANCHES),
            },
            "friction_availability_gate": {
                "fields": [
                    "washbasin_friction",
                    "tap_to_solve_redesign",
                    "option_became_obligation (bool)",
                    "buying_contexts (list>=2)",
                    "restored_channel (required if option_became_obligation=true)",
                ]
            },
            "mental_space_gate": {
                "fields": [
                    "category_entry_points (list 2..4)",
                    "can_sustain_functional_diff (bool)",
                    "one_line_sign (<=20 words)",
                ]
            },
            "naming_assets_gate": {
                "fields": [
                    "naming_decision (keep_name | create_or_rename)",
                    "anti_trend_check (bool, must be true)",
                    "distinctive_brand_assets (2..3 objects of {type, cue})",
                    "keep_rationale (if keep_name)",
                    "naming_route, chosen_name, medium_check (if create_or_rename)",
                ],
                "naming_route": list(NAMING_ROUTES),
            },
            "value_distribution_gate": {
                "fields": [
                    "shared_capacity_mixed_needs (bool)",
                    "niche_weird_insight (bool)",
                    "launch_channel_plan",
                    "tiers (>=2 objects of {name, buyer_preoccupation, competitive_set, cross_subsidy_role}) if shared_capacity_mixed_needs=true",
                    "single_sku_guardrail, availability_psychology, positive_externality if shared_capacity_mixed_needs=false",
                ]
            },
            "darwinian_stress_test": {
                "fields": [
                    "galapagos_category",
                    "borrowed_mechanism",
                    "spreadsheet_discomfort",
                    "logo_swap_passed (bool, must be true)",
                    "experiments (2..3 objects of {hypothesis, action, observable_metric, pass_threshold})",
                ]
            },
        },
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("describe", help="Print schema and valid options for every decision-tree node")

    p_start = sub.add_parser("start", help="Start a Brand Alchemy decision-tree session (Node 0)")
    p_start.add_argument("input", help="JSON file or - for stdin")

    p_adv = sub.add_parser("advance", help="Validate and advance the next node in the decision tree")
    p_adv.add_argument("input", help="JSON file or - for stdin")

    p_fin = sub.add_parser("finalize", help="Finalize a completed session into a Brand Alchemy Blueprint")
    p_fin.add_argument("input", help="JSON file or - for stdin")
    p_fin.add_argument("--format", choices=("json", "markdown"), default="json")

    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        if args.command == "describe":
            print(json.dumps(describe_schema(), ensure_ascii=False, indent=2))
            return 0

        data = read_json(args.input)
        if args.command == "start":
            result = start_session(data)
            print(json.dumps(result, ensure_ascii=False, indent=2))
        elif args.command == "advance":
            result = advance_session(data)
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            result = finalize_session(data)
            if args.format == "markdown":
                print(render_markdown(result), end="")
            else:
                print(json.dumps(result, ensure_ascii=False, indent=2))
    except DecisionTreeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
