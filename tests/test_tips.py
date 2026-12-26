from model import MODEL
from tips import TIPS, choose


def test_every_question_has_a_tip():
    assert set(TIPS) == set(MODEL["questions"])


def test_tips_follow_the_highest_answers():
    chosen = choose({"q1": 1, "q2": 0, "q3": 3, "q4": 1, "q6": 1, "q8": 0})
    assert chosen[0] == TIPS["q3"] and len(chosen) == 3


def test_no_tips_when_nothing_bothers_the_person():
    assert choose({q: 0 for q in TIPS}) == []
