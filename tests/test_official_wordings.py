"""The guide's official wordings given to the grader (specs/LEARN-2-3.md §4.5)."""

from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import grading_fixtures

from app import official_wordings
from app.catalogue import load as load_catalogue


def test_every_entry_matches_the_catalogue():
    assert official_wordings.check(load_catalogue().questions) == []


def test_lookup_is_by_sub_item_and_language():
    assert official_wordings.for_item(476, 0, "fr") == ("www.itu.int",)
    assert official_wordings.for_item(448, 4, "fr") == ("La force de vos signaux varie-t-elle ?",)
    assert official_wordings.for_item(448, 4, "de") == ("Schwankt die Stärke Ihrer Zeichen?",)
    assert official_wordings.for_item(448, 6, "fr") == ()
    assert official_wordings.for_item(471, 0, "de") == ()  # the guide's French list stays French


def test_notes_are_kept_apart_from_wordings():
    notes = official_wordings.notes_for_item(449, 3, "fr")
    assert len(notes) == 1 and "QRM" in notes[0]
    assert official_wordings.for_item(449, 3, "fr") == ("Je suis troublé par des parasites atmosphériques.",)
    german = official_wordings.notes_for_item(449, 3, "de")
    assert len(german) == 1 and "Parasiten" in german[0] and german != notes


def test_check_reports_bad_entries(tmp_path):
    bad = tmp_path / "w.yaml"
    bad.write_text(
        "439:\n  0:\n    - {text: x, source: ilr-guide-2023 p.1}\n"
        "448:\n  9:\n    - {text: x, source: ilr-guide-2023 p.1}\n"
        "476:\n  0:\n    - {text: www.itu.org, source: ilr-guide-2023 p.36}\n    - {text: y, source: web}\n"
    )
    problems = official_wordings.check(load_catalogue().questions, bad)
    assert any("439: not an open question" in p for p in problems)
    assert any("448 item 9: no such sub-item" in p for p in problems)
    assert any("same as the catalogue's reference" in p for p in problems)
    assert any("`source` must be" in p for p in problems)


def test_check_german_entries(tmp_path):
    """specs/LEARN-DE.md §2.5: a `de` entry is a decision, compared with the
    German reference or, where there is none, the neutral cell."""
    bad = tmp_path / "w.yaml"
    bad.write_text(
        "452:\n  0:\n    - {lang: de, text: MAYDAY, source: decision 2026-09-27}\n"
        "495:\n  0:\n    - {lang: de, text: BASE, source: ilr-guide-2023 p.9}\n"
        "    - {lang: en, text: BASE, source: decision 2026-09-27}\n"
        "476:\n  0:\n    - {lang: de, text: www.itu.int, source: decision 2026-09-27}\n"
    )
    problems = official_wordings.check(load_catalogue().questions, bad)
    assert any("452 item 0: the same as the catalogue's reference" in p for p in problems)
    assert any("495 item 0: a German entry's `source` must be `decision" in p for p in problems)
    assert any("495 item 0: `lang` must be one of fr, de" in p for p in problems)
    assert not any(p.startswith("476") for p in problems), problems


def test_lookup_keeps_the_languages_apart(tmp_path, monkeypatch):
    path = tmp_path / "w.yaml"
    path.write_text(
        "468:\n  0:\n    - {text: fr, source: decision 2026-09-27}\n"
        "    - {lang: de, text: de, source: decision 2026-09-27}\n"
        "    - {lang: de, note: Hinweis, source: decision 2026-09-27}\n"
    )
    load = official_wordings._load
    monkeypatch.setattr(official_wordings, "_load", lambda: load(path))
    assert official_wordings.for_item(468, 0, "fr") == ("fr",)
    assert official_wordings.for_item(468, 0, "de") == ("de",)
    assert official_wordings.notes_for_item(468, 0, "de") == ("Hinweis",)
    assert official_wordings.notes_for_item(468, 0, "fr") == ()


def test_the_novice_regulation_rows_where_guide_and_catalogue_differ_are_covered():
    """specs/LEARN-NOVICE.md §1.3, regulation part."""
    required = {
        491: ["ECC (05)06 et le rapport ERC 32"],
        493: ["toutes les bandes", "5351,5-5366,5 kHz"],
        501: ["ECC REC (05)06", "TR 61-01"],
        503: ["plus de 50 W", "50 W ou plus", "à partir de 50 W"],
        504: ["classe 3", "classe 1", "deux classes"],
    }
    for qid, phrases in required.items():
        given = " ".join(
            official_wordings.for_item(qid, 0, "fr") + official_wordings.notes_for_item(qid, 0, "fr")
        )
        for phrase in phrases:
            assert phrase in given, f"{qid}: {phrase}"


def test_a_note_may_rest_on_a_golden_case_but_a_wording_may_not(tmp_path):
    path = tmp_path / "w.yaml"
    path.write_text(
        "508:\n  0:\n    - {note: n, source: golden case 508-no}\n"
        "    - {text: t, source: golden case 508-no}\n"
        "    - {lang: de, note: n, source: golden case 508-no}\n"
    )
    problems = official_wordings.check(load_catalogue().questions, path)
    assert len(problems) == 2, problems
    assert all("508 item 0" in p and "`source` must be" in p for p in problems)


def test_every_golden_case_a_note_rests_on_exists():
    ids = {c[0] for c in grading_fixtures.CASES}
    named = re.findall(r"source: golden case (\S+)", official_wordings.PATH.read_text())
    assert named and set(named) <= ids, set(named) - ids
