"""The resume playbook: four versions, how one is chosen, and how it is read back.

The choice itself is the model's, made while it builds the evidence map. What
can be tested without a model is everything around it: that every version
points only at projects the bank has, that the choice is parsed from the map
reliably, that a map which names no version still gets a sensible one, and
that the routing rules a writer is shown are the ones the brief set out.
"""

import json
import unittest

import resume_versions as rv
from experience_bank import project_ids

AI_POSTING = """AI Product Manager, Agents. You will own our LLM-powered agent
platform, define evals and model behavior, and ship generative AI features.
Experience with RAG, prompt design and agentic workflows required."""

PLATFORM_POSTING = """Technical Product Manager, Integrations. Own our public APIs
and partner integrations platform. Work with developers on SDK and API design,
infrastructure, data pipeline and architecture decisions."""

GROWTH_POSTING = """Senior Product Manager, Growth. Own activation, conversion and
retention for our two-sided marketplace. Run experiments, improve the funnel and
partner with go-to-market."""

FDE_POSTING = """Forward Deployed AI Strategist. Work directly with customers to
deploy our AI platform inside their organizations, run implementation and
measure ROI."""

PM_WITH_DEPLOY_WORDS = """Product Manager. Own the roadmap for our customer
experience product, improve engagement and conversion, and coordinate the
deployment of new features with engineering."""


class Playbook(unittest.TestCase):
    def test_four_versions(self):
        self.assertEqual(rv.VERSION_KEYS,
                         ("general_pm", "ai_pm", "technical_pm", "deployment_strategist"))

    def test_every_referenced_project_exists_in_the_bank(self):
        known = set(project_ids())
        for key, version in rv.VERSIONS.items():
            for employer, ids in version["lead"].items():
                for pid in ids:
                    self.assertIn(pid, known, f"{key}.lead.{employer}")
            for pid in version["optional"]:
                self.assertIn(pid, known, f"{key}.optional")
        for competency, ids in rv.COMPETENCY_MAP.items():
            for pid in ids:
                if "(" not in pid:
                    self.assertIn(pid, known, competency)

    def test_versions_differ_in_substance_not_just_summary(self):
        leads = {k: v["lead"]["JPMorgan Chase"][0] for k, v in rv.VERSIONS.items()}
        axial = {k: v["lead"]["Axial"][0] for k, v in rv.VERSIONS.items()}
        self.assertGreater(len(set(leads.values()) | set(axial.values())), 3)
        skills = [tuple(v["skills"]) for v in rv.VERSIONS.values()]
        self.assertEqual(len(skills), len(set(skills)))

    def test_axial_carries_the_general_resume(self):
        alloc = rv.VERSIONS["general_pm"]["allocation"]
        self.assertEqual(alloc["JPMorgan Chase"], 3)
        self.assertEqual(alloc["Axial"], "5-6")

    def test_ai_version_leads_axial_with_customer_facing_ai(self):
        self.assertEqual(rv.VERSIONS["ai_pm"]["lead"]["Axial"][0], "axial.ai_headlines")

    def test_routing_is_by_mandate_not_title(self):
        self.assertIn("Do not choose by job title", rv.ROUTING["rule"])
        destinations = {row[1] for row in rv.ROUTING["table"]}
        for key in rv.VERSION_KEYS:
            self.assertTrue(any(key in d for d in destinations), key)

    def test_the_playbook_serializes_deterministically(self):
        self.assertEqual(json.dumps(rv.PLAYBOOK, indent=2), json.dumps(rv.PLAYBOOK, indent=2))


class ParseVersion(unittest.TestCase):
    def test_the_stated_line(self):
        self.assertEqual(rv.parse_version("RESUME VERSION: ai_pm\n\n## Role analysis"), "ai_pm")

    def test_tolerates_bold_backticks_and_trailing_words(self):
        self.assertEqual(rv.parse_version("**RESUME VERSION:** `technical_pm`"), "technical_pm")
        self.assertEqual(rv.parse_version("Resume version: ai_pm — evaluation emphasis"), "ai_pm")

    def test_tolerates_the_label_instead_of_the_key(self):
        self.assertEqual(rv.parse_version("RESUME VERSION: Deployment Strategist"),
                         "deployment_strategist")
        self.assertEqual(rv.parse_version("RESUME VERSION: General PM"), "general_pm")

    def test_none_when_absent_or_unknown(self):
        self.assertIsNone(rv.parse_version("| Requirement | Priority |"))
        self.assertIsNone(rv.parse_version("RESUME VERSION: designer"))


class KeywordFallback(unittest.TestCase):
    def test_routes_the_obvious_cases(self):
        self.assertEqual(rv.keyword_route(AI_POSTING)["version"], "ai_pm")
        self.assertEqual(rv.keyword_route(PLATFORM_POSTING)["version"], "technical_pm")
        self.assertEqual(rv.keyword_route(GROWTH_POSTING)["version"], "general_pm")
        self.assertEqual(rv.keyword_route(FDE_POSTING)["version"], "deployment_strategist")

    def test_deployment_needs_an_explicit_deployment_role(self):
        """'Deployment of new features' does not make a PM role a deployment role."""
        self.assertEqual(rv.keyword_route(PM_WITH_DEPLOY_WORDS)["version"], "general_pm")

    def test_empty_posting_gets_the_default(self):
        self.assertEqual(rv.keyword_route("")["version"], rv.DEFAULT_VERSION)


class Route(unittest.TestCase):
    def test_the_map_s_choice_wins_over_keywords(self):
        routing = rv.route("RESUME VERSION: general_pm", AI_POSTING)
        self.assertEqual(routing["version"], "general_pm")
        self.assertEqual(routing["source"], "evidence_map")
        self.assertEqual(routing["keyword_version"], "ai_pm")

    def test_fallback_when_the_map_is_silent(self):
        routing = rv.route("| no version here |", PLATFORM_POSTING)
        self.assertEqual(routing["version"], "technical_pm")
        self.assertEqual(routing["source"], "keyword_fallback")
        self.assertEqual(routing["label"], "Technical / Platform Product Manager")

    def test_instructions_name_the_version_and_its_takeaway(self):
        text = rv.version_instructions("ai_pm")
        self.assertIn("RESUME VERSION FOR THIS RUN: ai_pm", text)
        self.assertIn(rv.VERSIONS["ai_pm"]["recruiter_takeaway"], text)


WITH_SUMMARY = """# Jane Example
**AI Product Manager**
New York · jane@example.com

## Summary
Product Manager who pairs marketplace ownership with applied AI evaluation work.

## Work Experience
### AI Product Manager — Acme | March 2024 - Present
- **Eval framework** — Defined the quality bar.

## Skills
- SQL
"""


class Summary(unittest.TestCase):
    def test_omitted_by_default_and_every_version_says_when(self):
        self.assertIn("Omit", rv.SUMMARY_RULES["default"])
        self.assertEqual(rv.VERSIONS["general_pm"]["summary_default"]["default"], "omit")
        for key in ("ai_pm", "technical_pm", "deployment_strategist"):
            self.assertEqual(rv.VERSIONS[key]["summary_default"]["default"], "conditional", key)
        for key, version in rv.VERSIONS.items():
            self.assertTrue(version["summary_default"]["when"], key)

    def test_the_rules_carry_the_brief_s_limits(self):
        construction = " ".join(rv.SUMMARY_RULES["construction"])
        self.assertIn("40-65 words", construction)
        self.assertIn("no more than four rendered lines", construction)
        self.assertIn("Product Manager first", construction)
        self.assertIn("'approximately four years'", construction)
        self.assertEqual(len(rv.SUMMARY_RULES["final_test"]), 4)
        self.assertIn("summary_rules", rv.PLAYBOOK)

    def test_the_map_s_decision_is_read(self):
        self.assertEqual(rv.parse_summary("Summary: OMIT — the bullets carry it"), "omit")
        self.assertEqual(rv.parse_summary("- **Summary:** INCLUDE — connects AI and PM"), "include")
        self.assertIsNone(rv.parse_summary("## Selected experience\n- no decision here"))

    def test_a_silent_map_falls_back_to_the_version_default(self):
        self.assertEqual(rv.summary_decision("", "general_pm"),
                         {"decision": "omit", "source": "version_default"})
        self.assertEqual(rv.summary_decision("", "ai_pm")["decision"], "writer")
        self.assertEqual(rv.summary_decision("Summary: INCLUDE — x", "general_pm"),
                         {"decision": "include", "source": "evidence_map"})

    def test_drop_summary_removes_only_that_section(self):
        dropped, removed = rv.drop_summary(WITH_SUMMARY)
        self.assertTrue(removed)
        self.assertNotIn("## Summary", dropped)
        self.assertNotIn("marketplace ownership", dropped)
        for kept in ("# Jane Example", "**AI Product Manager**", "## Work Experience",
                     "Defined the quality bar", "## Skills"):
            self.assertIn(kept, dropped)
        self.assertEqual(rv.drop_summary(dropped), (dropped, False))

    def test_summary_words(self):
        self.assertEqual(rv.summary_words(WITH_SUMMARY), 11)
        self.assertEqual(rv.summary_words(rv.drop_summary(WITH_SUMMARY)[0]), 0)

    def test_omit_tells_the_writer_plainly(self):
        self.assertIn("OMIT", rv.summary_instructions({"decision": "omit"}))
        self.assertIn("40-65 words", rv.summary_instructions({"decision": "include"}))


if __name__ == "__main__":
    unittest.main()
