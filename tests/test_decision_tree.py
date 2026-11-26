"""Unit tests for the Brand Alchemy decision-tree state machine."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import decision_tree as dt  # noqa: E402


def sample_new_brand_answers() -> list[dict]:
    return [
        {
            "default_question": "How do we convince homeowners to hire us for full home renovations?",
            "rewritten_question": "How do we make getting a 45-minute household repair effortless?",
            "reframing_move": "opposite_rule",
            "forced_change": "Decline multi-week renovations and publish a direct phone line dedicated solely to sub-2-hour jobs.",
        },
        {
            "industry_benchmarks": ["Average project value", "Crew headcount", "Commercial tender pipeline"],
            "gap_branch": "cultural_incapability",
            "owned_gap": "Big builders cannot profitably mobilize for a 45-minute cracked basin or sticking door.",
            "refused_metrics": [
                "Average project value",
                "Multi-month backlog size",
                "Commercial tender volume",
            ],
        },
        {
            "washbasin_friction": "Homeowners leave broken fixtures for 18 months because getting quotes and chasing builders is exhausting.",
            "tap_to_solve_redesign": "Flat published call-out menu and one phone call or text photo for a fixed-slot booking.",
            "option_became_obligation": True,
            "buying_contexts": [
                "Busy homeowner who wants to text a photo on Sunday evening",
                "Older or hurried homeowner who wants to call a real person right now",
            ],
            "restored_channel": "Direct local phone number answered by a human alongside SMS photo quotes.",
        },
        {
            "category_entry_points": [
                "A washbasin cracks or a cupboard hinge snaps",
                "Landlord needs three tiny fixes between tenants",
                "Preparing a house for guests next weekend",
            ],
            "can_sustain_functional_diff": True,
            "one_line_sign": "Call Ron 01959-560000: I do the small jobs the builders don't want.",
        },
        {
            "naming_decision": "create_or_rename",
            "naming_route": "action_cta",
            "chosen_name": "Call Ron",
            "medium_check": "Fits cleanly on a two-postage-stamp parish magazine box and magnetic fridge card.",
            "anti_trend_check": True,
            "distinctive_brand_assets": [
                {"type": "verbal", "cue": "Name is the call to action ('Call Ron')"},
                {"type": "visual", "cue": "Bright yellow magnetic fridge card with bold phone number"},
            ],
        },
        {
            "shared_capacity_mixed_needs": True,
            "tiers": [
                {
                    "name": "Same-day emergency slot",
                    "buyer_preoccupation": "Stop the leak or fix the lock before guests arrive tonight",
                    "competitive_set": "Taking half a day off work or living with a broken fixture",
                    "cross_subsidy_role": "High-margin urgent calls subsidize dense local route coverage.",
                },
                {
                    "name": "Thursday neighborhood round",
                    "buyer_preoccupation": "Low-cost batching of nagging small repairs",
                    "competitive_set": "DIY weekend trip to the hardware store",
                    "cross_subsidy_role": "Fills quiet midweek hours with zero wasted van travel.",
                },
            ],
            "niche_weird_insight": True,
            "launch_channel_plan": "Parish magazines, local Facebook neighborhood groups, and fridge magnets left after every job.",
        },
        {
            "galapagos_category": "Fine dining (Eleven Madison Park coffee & beer sommeliers)",
            "borrowed_mechanism": "Treat the neglected nuisance job that big incumbents disdain as your signature craft.",
            "spreadsheet_discomfort": "Deliberately capping maximum job size at 2 hours and answering the phone personally instead of forcing a web form.",
            "logo_swap_passed": True,
            "experiments": [
                {
                    "hypothesis": "Naming the refused work ('small jobs builders don't want') beats generic 'general handyman' copy.",
                    "action": "Run two identical 2-stamp local ads across adjacent parishes with tracked phone numbers.",
                    "observable_metric": "Inbound repair calls per 1,000 households",
                    "pass_threshold": "At least 2x call volume on the 'small jobs' framing",
                },
                {
                    "hypothesis": "Adding a direct phone number alongside the online form increases booked repairs.",
                    "action": "Publish phone + SMS photo booking on half of flyers vs. web-form-only on the other half.",
                    "observable_metric": "Completed booked jobs within 14 days",
                    "pass_threshold": "At least 30% higher bookings with phone + SMS included",
                },
            ],
        },
    ]


class BrandAlchemyDecisionTreeTests(unittest.TestCase):
    def test_full_new_brand_path_and_markdown_render(self) -> None:
        state = dt.start_session(
            {
                "mode": "new_brand",
                "brand_name": "Pending",
                "category": "Local home repair",
                "offer_reality": "Solo tradesperson doing 30-to-120-minute household repairs",
                "buyer_context": "Homeowners with small broken items builders refuse",
                "constraints": ["Solo operator in one town", "Under £500 launch budget"],
                "existing_proof": ["15 years residential repair experience"],
                "assumptions": ["Local homeowners still read parish newsletters"],
            }
        )
        self.assertEqual(state["next_node"]["id"], "question_gate")

        for answer in sample_new_brand_answers():
            state = dt.advance_session({"state": state, "answer": answer})

        self.assertIsNone(state["next_node"])
        blueprint = dt.finalize_session(state)
        self.assertEqual(blueprint["brand_alchemy_blueprint"]["brand_name"], "Call Ron")
        self.assertEqual(
            blueprint["brand_alchemy_blueprint"]["nodes"]["mental_space_gate"]["strategy_branch"],
            "differentiation_plus_distinctiveness",
        )
        md = dt.render_markdown(blueprint)
        self.assertIn("# Brand Alchemy Blueprint: Call Ron", md)
        self.assertIn("Same-day emergency slot", md)
        self.assertIn("[ASSUMPTION TO VERIFY]", md)

    def test_repositioning_scarcity_and_keep_name_path(self) -> None:
        state = dt.start_session(
            {
                "mode": "repositioning",
                "brand_name": "Alder & Loom",
                "repositioning_branch": "trapped_equity",
                "protected_assets": ["Forest-green brass clasp", "Alder & Loom stamped crest"],
                "category": "Heritage leather travel bags",
                "offer_reality": "Small-batch repairable leather weekenders",
                "buyer_context": "Frequent travelers tired of disposable luggage",
                "constraints": ["Single workshop of 12 makers"],
                "existing_proof": ["82% of bags sold 10 years ago are still in active use"],
            }
        )
        self.assertEqual(state["reality_lock"]["repositioning_code"], "B3")
        self.assertIn("naming_assets_gate", state["priority_nodes"])

        answers = sample_new_brand_answers()
        # Adjust Node 4 to distinctiveness_first, Node 5 to keep_name, Node 6 to scarcity_and_longevity + broad_availability
        answers[3]["can_sustain_functional_diff"] = False
        answers[3]["one_line_sign"] = "Alder & Loom: the green-clasp weekender built to be repaired for 20 years."
        answers[4] = {
            "naming_decision": "keep_name",
            "keep_rationale": "Existing buyers already recognize the name and green brass clasp; renaming would destroy earned memory.",
            "anti_trend_check": True,
            "distinctive_brand_assets": [
                {"type": "visual", "cue": "Forest-green solid brass clasp on every bag"},
                {"type": "ritual", "cue": "Stamped workshop repair passport stitched inside the lid"},
            ],
        }
        answers[5] = {
            "shared_capacity_mixed_needs": False,
            "single_sku_guardrail": "Cap the flagship Weekender at 40% of workshop output so it cannot swallow the house identity.",
            "availability_psychology": "Release numbered seasonal workshop runs rather than permanent discounted surplus.",
            "positive_externality": "Free lifetime stitching and verified second-hand trade-in keep bags in use for 20+ years instead of landfill.",
            "niche_weird_insight": False,
            "launch_channel_plan": "Broad availability across flagship stores, repair pop-ups, and direct online + phone concierge.",
        }

        for answer in answers:
            state = dt.advance_session({"state": state, "answer": answer})

        blueprint = dt.finalize_session(state)
        nodes = blueprint["brand_alchemy_blueprint"]["nodes"]
        self.assertEqual(nodes["mental_space_gate"]["strategy_branch"], "distinctiveness_first")
        self.assertEqual(nodes["naming_assets_gate"]["chosen_name"], "Alder & Loom")
        self.assertEqual(nodes["value_distribution_gate"]["tier_branch"], "scarcity_and_longevity")
        self.assertEqual(nodes["value_distribution_gate"]["distribution_branch"], "broad_availability")
        md = dt.render_markdown(blueprint)
        self.assertIn("Forest-green brass clasp", md)
        self.assertIn("Single-SKU guardrail", md)

    def test_gate_rejections(self) -> None:
        base_state = dt.start_session(
            {
                "mode": "new_brand",
                "brand_name": "Pending",
                "category": "Test",
                "offer_reality": "Real product",
                "buyer_context": "Real buyers",
                "constraints": ["Small team"],
                "existing_proof": ["50 customers"],
            }
        )

        # Node 1 rejects cosmetic rephrasing of default question
        with self.assertRaises(dt.DecisionTreeError):
            dt.advance_session(
                {
                    "state": base_state,
                    "answer": {
                        "default_question": "How do we make taxis cheaper and faster?",
                        "rewritten_question": "How do we make taxis faster and cheaper?",
                        "reframing_move": "shift_moment",
                        "forced_change": "Lower fares 5%",
                    },
                }
            )

        answers = sample_new_brand_answers()
        s1 = dt.advance_session({"state": base_state, "answer": answers[0]})

        # Node 2 rejects fewer than 3 refused metrics
        bad_n2 = dict(answers[1], refused_metrics=["Metric A", "Metric B"])
        with self.assertRaises(dt.DecisionTreeError):
            dt.advance_session({"state": s1, "answer": bad_n2})

        s2 = dt.advance_session({"state": s1, "answer": answers[1]})

        # Node 3 requires restored_channel when option_became_obligation is true
        bad_n3 = dict(answers[2])
        del bad_n3["restored_channel"]
        with self.assertRaises(dt.DecisionTreeError):
            dt.advance_session({"state": s2, "answer": bad_n3})

        s3 = dt.advance_session({"state": s2, "answer": answers[2]})

        # Node 4 rejects >20-word sign
        bad_n4 = dict(
            answers[3],
            one_line_sign="We provide comprehensive end-to-end synergistic residential maintenance solutions with best-in-class reliability and customer satisfaction for modern discerning homeowners across the region today.",
        )
        with self.assertRaises(dt.DecisionTreeError):
            dt.advance_session({"state": s3, "answer": bad_n4})

        s4 = dt.advance_session({"state": s3, "answer": answers[3]})

        # Node 5 rejects dated era-trend name unless overridden
        bad_n5 = dict(answers[4], chosen_name="Fixify")
        with self.assertRaises(dt.DecisionTreeError):
            dt.advance_session({"state": s4, "answer": bad_n5})

        s5 = dt.advance_session({"state": s4, "answer": answers[4]})
        s6 = dt.advance_session({"state": s5, "answer": answers[5]})

        # Node 7 rejects failed logo-swap test
        bad_n7_logo = dict(answers[6], logo_swap_passed=False)
        with self.assertRaises(dt.DecisionTreeError):
            dt.advance_session({"state": s6, "answer": bad_n7_logo})

        # Node 7 rejects survey/focus-group experiments
        bad_n7_survey = dict(answers[6])
        bad_n7_survey["experiments"] = [
            {
                "hypothesis": "People like our name",
                "action": "Run a focus group of 12 homeowners",
                "observable_metric": "Survey preference score",
                "pass_threshold": "70% positive",
            },
            answers[6]["experiments"][1],
        ]
        with self.assertRaises(dt.DecisionTreeError):
            dt.advance_session({"state": s6, "answer": bad_n7_survey})

    def test_cli_describe_and_roundtrip(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts/decision_tree.py"), "describe"],
            check=True,
            capture_output=True,
            text=True,
        )
        schema = json.loads(proc.stdout)
        self.assertEqual(schema["version"], 1)
        self.assertIn("darwinian_stress_test", schema["nodes"])


if __name__ == "__main__":
    unittest.main()
