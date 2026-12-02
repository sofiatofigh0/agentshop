"""Education entries in the experience bank, and how inclusion is governed."""

import unittest

import json

from experience_bank import (EXPERIENCE_BANK, PERSONAL_BACKGROUND, blocked_claims,
                             missing_fields, project_ids, usable_metrics)


def entry(institution):
    return next(e for e in EXPERIENCE_BANK["education"] if e["institution"] == institution)


class Education(unittest.TestCase):
    def test_every_entry_says_when_it_is_listed(self):
        for item in EXPERIENCE_BANK["education"]:
            self.assertIn(item["include"], ("always", "when_relevant"), item["institution"])
            if item["include"] == "when_relevant":
                self.assertTrue(item.get("use_when"), item["institution"])

    def test_flatiron_is_on_every_resume_with_the_year_only(self):
        flatiron = entry("Flatiron School")
        self.assertEqual(flatiron["include"], "always")
        self.assertEqual(flatiron["dates"], "2020")          # no invented month
        self.assertEqual(flatiron["source"], "candidate_provided")
        self.assertIn("Full-Stack", flatiron["credential"])

    def test_the_ib_is_listed_only_where_it_helps(self):
        ib = entry("Tehran International School")
        self.assertEqual(ib["include"], "when_relevant")
        self.assertEqual(ib["location"], "Tehran, Iran")
        self.assertEqual(ib["dates"], "")                    # none given, none invented
        self.assertIn("international", ib["use_when"])

    def test_columbia_is_unchanged(self):
        columbia = entry("Columbia University")
        self.assertEqual(columbia["dates"], "September 2015 - May 2019")
        self.assertEqual(columbia["source"], "verified_resume")
        self.assertEqual(columbia["include"], "always")

    def test_newest_first(self):
        self.assertEqual([e["institution"] for e in EXPERIENCE_BANK["education"]][:2],
                         ["Flatiron School", "Columbia University"])

    def test_the_personal_story_names_the_same_bootcamp(self):
        self.assertIn("Flatiron School", PERSONAL_BACKGROUND["transition_story"]["fact"])

    def test_no_placeholders(self):
        self.assertEqual(missing_fields(), [])


def project(pid):
    return project_ids()[pid][1]


def usable_text(pid):
    """Everything the generator may state about one project."""
    p = project(pid)
    return json.dumps({k: v for k, v in p.items() if k != "possible_metric_to_validate"})


class Guardrails(unittest.TestCase):
    """The brief's accuracy rules, pinned where a later edit could undo them."""

    def test_unconfirmed_claims_only_live_where_they_are_stripped(self):
        """needs_validation outside a possible_metric_to_validate list would
        reach the model, since only those lists are removed."""
        def walk(node, inside):
            if isinstance(node, dict):
                if node.get("source") == "needs_validation":
                    self.assertTrue(inside, node)
                for key, value in node.items():
                    walk(value, inside or key == "possible_metric_to_validate")
            elif isinstance(node, list):
                for value in node:
                    walk(value, inside)
        walk(EXPERIENCE_BANK, False)

    def test_every_project_has_a_unique_id_and_a_short_label(self):
        ids = list(project_ids())
        self.assertEqual(len(ids), len(set(ids)))
        for pid, (_, p) in project_ids().items():
            self.assertTrue(1 <= len(p["label"].split()) <= 3, pid)

    def test_jpmorgan_title_is_the_confirmed_one(self):
        jpm = EXPERIENCE_BANK["roles"][0]
        self.assertEqual(jpm["title"], "AI Product Manager, Senior Associate")
        self.assertEqual(jpm["dates"], "March 2026 - Present")

    def test_the_60_percent_is_a_share_of_supply_not_of_deal_flow(self):
        text = usable_text("axial.partner_integrations")
        self.assertIn("represented 60% of", text)
        self.assertNotIn("60% of platform deal flow", text)
        self.assertNotIn("60%+", text.replace("'60%+'", ""))

    def test_the_39_percent_is_scoped_to_the_two_partners(self):
        metric = next(m for m in project("axial.partner_integrations")["metrics"]
                      if m["claim"].startswith("39%"))
        self.assertIn("Transworld and Sunbelt", metric["claim"])
        self.assertIn("never to total marketplace supply", metric["caveat"])

    def test_conversion_is_never_solely_attributed_to_smartshare(self):
        metric = next(m for m in project("axial.smartshare")["metrics"]
                      if "35% to 58%" in m["claim"])
        self.assertIn("contributing to", metric["caveat"])

    def test_retention_and_unverified_figures_are_blocked(self):
        blocked = " ".join(c for _, _, c in blocked_claims())
        for figure in ("18% mobile buyer retention", "12%", "48 hours to 24 hours",
                       "60% improvement in front-end", "voting mechanism"):
            self.assertIn(figure, blocked)
        usable = " ".join(c for *_, c in usable_metrics())
        self.assertNotIn("retention improvement", usable)

    def test_in_development_work_claims_no_outcome(self):
        p = project("jpm.advisor_intelligence")
        self.assertEqual(p["status"], "in_development")
        self.assertEqual(p["metrics"], [])
        self.assertEqual(p["results"], [])
        for action in p["actions"]:
            self.assertFalse(action.startswith(("Built", "Launched", "Shipped")), action)

    def test_passport_carries_no_outcome_metric(self):
        self.assertEqual(project("axial.passport")["metrics"], [])
        self.assertIn("Never attach", project("axial.passport")["metric_warning"])

    def test_rollout_targets_stay_targets(self):
        text = usable_text("jpm.meeting_summarization")
        self.assertIn("targeting ~5,000", text)
        self.assertIn("estimated", text)

    def test_origination_is_recorded_where_it_was_not_hers(self):
        for pid in ("axial.mobile", "jpm.meeting_summarization"):
            self.assertIn("Never claim", project(pid)["origination"])
        self.assertIn("Sofia's idea", project("axial.smartshare")["origination"])

    def test_team_sizes_are_never_direct_reports(self):
        metric = next(m for m in project("axial.mobile")["metrics"]
                      if "7 engineers" in m["claim"])
        self.assertIn("never direct reports", metric["caveat"])


if __name__ == "__main__":
    unittest.main()
