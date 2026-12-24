"""Routing metadata regression tests.

These tests score requests against the real Skill descriptions by shared words.
They detect descriptions that lose their distinctions. They do NOT measure how
ChatGPT, Claude or any other model selects Skills. See docs/routing-tests.md.
"""
import collections
import json
import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KINDS = {"pair", "clear", "ambiguous", "none", "live"}
REQUIRED_PAIRS = {
    "seo-strategy-vs-audit": {"seo-strategist", "seo-content-audit"},
    "diagnosis-vs-report": {"campaign-performance", "marketing-report-generator"},
    "linkedin-content-vs-ads": {"linkedin-content-creator", "linkedin-ads-optimizer"},
    "strategy-vs-agency-growth": {"marketing-strategy", "agency-growth-strategy"},
    "social-strategy-vs-content": {"social-media-strategy", "social-copywriter"},
}
STOPWORDS = set(
    "a an and are as at be but by can did do does each for from has have help how i if in into is it its "
    "just me my need not of on or our should so that the their them they this to up us use user users want "
    "wants was we what when where which who why will with you your asks shares needs such including look "
    "looks make".split()
)


def load_descriptions():
    result = {}
    for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
        match = re.search(r"(?m)^description: (.+)$", path.read_text(encoding="utf-8"))
        result[path.parent.name] = match.group(1)
    return result


def stem(word):
    for suffix in ("ing", "ies", "es", "ed", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            word = word[: -len(suffix)] + ("y" if suffix == "ies" else "")
            break
    return word[:-1] if word.endswith("e") and len(word) > 4 else word


def words(text):
    return {stem(w) for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOPWORDS}


def redirects(description):
    """Skill names that a description sends the user to."""
    found = set()
    for clause in re.findall(r"Not for .*?; use (.*?)(?:\.(?= |$))", description):
        found.update(re.findall(r"[a-z]+(?:-[a-z]+)+", clause))
    return found


class Matcher:
    """Transparent word-overlap baseline. The 'Not for' text is excluded."""

    def __init__(self, descriptions):
        self.terms = {n: words(n.replace("-", " ") + " " + d.split("Not for")[0]) for n, d in descriptions.items()}
        self.frequency = collections.Counter(t for terms in self.terms.values() for t in terms)

    def score(self, prompt, name):
        shared = words(prompt) & self.terms[name]
        total = sum(math.log(1 + len(self.terms) / self.frequency[t]) for t in shared)
        return total / math.sqrt(len(self.terms[name]))

    def best(self, prompt):
        return max(self.terms, key=lambda name: self.score(prompt, name))


class SkillRoutingMetadataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.descriptions = load_descriptions()
        cls.cases = json.loads((ROOT / "tests" / "skill-routing-cases.json").read_text(encoding="utf-8"))["cases"]
        cls.matcher = Matcher(cls.descriptions)

    def of_kind(self, *kinds):
        return [case for case in self.cases if case["kind"] in kinds]

    def test_cases_are_well_formed_and_use_real_skill_names(self):
        self.assertEqual(len({c["id"] for c in self.cases}), len(self.cases))
        self.assertEqual({c["kind"] for c in self.cases}, KINDS)
        for case in self.cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["prompt"].strip())
                self.assertLessEqual(set(case["expected"]) | set(case["reject"]), set(self.descriptions))
                self.assertFalse(set(case["expected"]) & set(case["reject"]))
                self.assertEqual(bool(case["expected"]), case["kind"] != "none")

    def test_required_pairs_have_a_request_for_each_side(self):
        covered = collections.defaultdict(set)
        for case in self.of_kind("pair"):
            covered[case["pair"]].update(case["expected"])
        for pair, names in REQUIRED_PAIRS.items():
            self.assertEqual(covered[pair], names)

    def test_paired_skills_point_to_each_other(self):
        for pair, (left, right) in REQUIRED_PAIRS.items():
            with self.subTest(pair=pair):
                self.assertIn(right, redirects(self.descriptions[left]))
                self.assertIn(left, redirects(self.descriptions[right]))

    def test_every_redirect_names_another_real_skill(self):
        for name, description in self.descriptions.items():
            with self.subTest(skill=name):
                targets = redirects(description)
                self.assertTrue(targets)
                self.assertLessEqual(targets, set(self.descriptions) - {name})

    def test_clear_and_paired_requests_match_the_expected_description_best(self):
        for case in self.of_kind("clear", "pair"):
            with self.subTest(case=case["id"], prompt=case["prompt"]):
                self.assertEqual(self.matcher.best(case["prompt"]), case["expected"][0])

    def test_rejected_skills_match_worse_than_expected_ones(self):
        for case in self.of_kind("clear", "pair", "ambiguous"):
            best = max(self.matcher.score(case["prompt"], name) for name in case["expected"])
            for name in case["reject"]:
                with self.subTest(case=case["id"], rejected=name):
                    self.assertLess(self.matcher.score(case["prompt"], name), best)

    def test_ambiguous_requests_record_the_intended_behavior(self):
        for case in self.of_kind("ambiguous"):
            with self.subTest(case=case["id"]):
                self.assertTrue(case["note"])
                if case["behavior"] == "primary":
                    self.assertEqual(self.matcher.best(case["prompt"]), case["expected"][0])
                else:
                    self.assertEqual(case["behavior"], "clarify")
                    self.assertGreater(len(case["expected"]), 1)

    def test_unrelated_requests_match_worse_than_any_clear_request(self):
        weakest = min(self.matcher.score(c["prompt"], c["expected"][0]) for c in self.of_kind("clear", "pair"))
        for case in self.of_kind("none"):
            with self.subTest(case=case["id"]):
                best = self.matcher.best(case["prompt"])
                self.assertLess(self.matcher.score(case["prompt"], best), weakest)


if __name__ == "__main__":
    unittest.main()
