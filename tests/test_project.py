import pandas as pd
import pytest

import load
from model import MODEL, probability
from questions import ANSWERS, QUESTIONS


def answers(value):
    return {q: value for q in QUESTIONS}


def test_probability_rises_with_worse_answers():
    values = [probability(answers(v)) for v in range(4)]
    assert values == sorted(values) and values[0] < 0.01 and values[3] > 0.99


def test_label_uses_the_standard_cut_off():
    nine = dict(answers(1), q1=2)
    table = pd.DataFrame([nine, dict(nine, q2=2)])
    assert load.label(table).tolist() == [0, 1]


def test_invalid_answers_are_removed():
    assert len(load.keep_valid(pd.DataFrame([answers(1), dict(answers(1), q3=9), dict(answers(1), q4=None)]))) == 1


def test_google_form_export_is_understood(tmp_path):
    row = {f"Over the last two weeks [{text}]": ANSWERS[2] for text in QUESTIONS.values()}
    path = tmp_path / "form.csv"
    pd.DataFrame([{"Timestamp": "2027/01/01", **row}]).to_csv(path, index=False)
    assert load.own_survey(path).iloc[0].tolist() == [2] * 8


def test_missing_question_is_reported(tmp_path):
    path = tmp_path / "form.csv"
    pd.DataFrame([{"Timestamp": "x"}]).to_csv(path, index=False)
    with pytest.raises(SystemExit):
        load.own_survey(path)


def test_model_uses_six_questions():
    assert len(MODEL["questions"]) == len(MODEL["weights"]) == 6
