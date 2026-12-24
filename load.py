"""Load each survey as columns q1 to q8, with every answer scored 0 to 3."""
from pathlib import Path

import pandas as pd

from questions import ANSWERS, CUTOFF, QUESTIONS

DATA = Path(__file__).parent / "data"
ITEMS = list(QUESTIONS)


def keep_valid(table: pd.DataFrame) -> pd.DataFrame:
    """Keep only people who answered all eight questions with a value from 0 to 3."""
    table = table.apply(pd.to_numeric, errors="coerce")
    return table[table.isin([0, 1, 2, 3]).all(axis=1)].astype(int).reset_index(drop=True)


def students() -> pd.DataFrame:
    """1,977 university students. The first eight PHQ-9 questions are columns 26 to 33."""
    table = pd.read_csv(DATA / "students.csv").iloc[:, 26:34]
    table.columns = ITEMS
    return keep_valid(table)


def us_adults() -> pd.DataFrame:
    """US adults from the NHANES health survey, never used for training."""
    table = pd.read_csv(DATA / "us_adults.csv")[[f"DPQ0{i}0" for i in range(1, 9)]]
    table.columns = ITEMS
    return keep_valid(table)


def own_survey(path) -> pd.DataFrame:
    """Your Google Form responses. Columns are matched by the start of each question."""
    raw = pd.read_csv(path)
    table = pd.DataFrame(index=raw.index)
    for item, text in QUESTIONS.items():
        found = [c for c in raw.columns if text[:25].lower() in c.lower()]
        if len(found) != 1:
            raise SystemExit(f"Could not find one column for: {text}")
        table[item] = raw[found[0]].map(lambda v: ANSWERS.index(v) if v in ANSWERS else v)
    return keep_valid(table)


def label(table: pd.DataFrame) -> pd.Series:
    """1 when the full eight-question score reaches the screening cut-off."""
    return (table[ITEMS].sum(axis=1) >= CUTOFF).astype(int)
