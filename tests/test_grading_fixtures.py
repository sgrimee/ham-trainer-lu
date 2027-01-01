"""The golden grading cases cover the questions their specs name: German
(specs/LEARN-DE.md §2.5) and the NOVICE regulation part (specs/LEARN-NOVICE.md §4)."""

from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import grading_fixtures  # noqa: E402

from app import spelling  # noqa: E402
from app.catalogue import load  # noqa: E402


def test_every_llm_graded_open_base_question_has_german_cases():
    open_base = {
        q["id"]
        for q in load().filter("base")
        if q["kind"] == "open" and q["id"] not in spelling.SPELLING_QUESTIONS
    }
    covered = {int(c[0].split("-")[0].split(".")[0]) for c in grading_fixtures.GERMAN}
    assert covered == open_base


def test_german_cases_are_german_and_graded_against_the_catalogue():
    for case in grading_fixtures.GERMAN:
        cid, lang, question, reference = case[:4]
        assert lang == "de", cid
        q = load().get(int(cid.split("-")[0].split(".")[0]))
        assert question.startswith(q["text"]["de"]), cid
        assert any((i["text"].get("de") or i["text"]["fr"]) == reference for i in q["answer"]), cid


NOVICE_REGULATION_OPEN = 26  # specs/LEARN-NOVICE.md §1.1


def test_every_novice_regulation_question_has_the_four_kinds_of_case():
    """specs/LEARN-NOVICE.md §4: the reference, a paraphrase, an incomplete
    answer and a classic mistake, told apart by the case id's suffix."""
    cat = load()
    questions = {
        q["id"]
        for q in cat.filter("novice")
        if q["kind"] == "open" and q["section"].startswith("3") and "base" not in q["tags"]
    }
    assert len(questions) == NOVICE_REGULATION_OPEN
    cases = {c[0]: c for c in grading_fixtures.NOVICE_REGULATION}
    assert len(cases) == len(grading_fixtures.NOVICE_REGULATION), "duplicate case id"
    assert {int(cid.split("-")[0]) for cid in cases} == questions
    for qid in sorted(questions):
        _, _, _, reference, answer, expected, *_ = cases[f"{qid}-ref"]
        assert (answer, expected) == (reference, "correct"), qid
        _, _, _, _, answer, expected, *_ = cases[f"{qid}-para"]
        assert answer != reference and expected == "correct", qid
        for kind in ("partial", "wrong"):
            assert cases[f"{qid}-{kind}"][5] in ("partial", "incorrect"), f"{qid}-{kind}"


def test_the_golden_set_runs_the_novice_regulation_cases():
    assert set(grading_fixtures.NOVICE_REGULATION) <= set(grading_fixtures.CASES)
