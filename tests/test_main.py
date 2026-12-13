import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import CANDIDATES, best, score


def test_pool_size():
    assert len(CANDIDATES) == 12


def test_every_note_names_its_place():
    for line in CANDIDATES:
        assert line.startswith("On ")


def test_winner_unique():
    assert CANDIDATES.count(best()) == 1


def test_notes_fit_one_square():
    for line in CANDIDATES:
        assert len(line.split()) <= 26


def test_scores_deterministic():
    assert [score(c) for c in CANDIDATES] == [score(c) for c in CANDIDATES]
