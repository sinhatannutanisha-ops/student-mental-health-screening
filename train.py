"""Find a short set of questions that predicts the full questionnaire result.

Run: python train.py      Writes model.json (used by the app) and metrics.json.
"""
import json
from itertools import combinations
from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split

import load

SEED = 42
N_QUESTIONS = 6
HERE = Path(__file__).parent


def new_model():
    return LogisticRegression(C=10, max_iter=2000)


def scores(actual, predicted) -> dict:
    return {
        "people": len(actual),
        "accuracy": accuracy_score(actual, predicted),
        "precision": precision_score(actual, predicted, zero_division=0),
        "recall": recall_score(actual, predicted, zero_division=0),
        "always_guess_common_answer": float(max(actual.mean(), 1 - actual.mean())),
        "confusion": confusion_matrix(actual, predicted, labels=[0, 1]).tolist(),
    }


def choose_questions(X, y, size):
    """Try every set of this size using cross-validation on the training data only."""
    folds = StratifiedKFold(5, shuffle=True, random_state=1)
    return list(max(combinations(load.ITEMS, size),
                    key=lambda c: cross_val_score(new_model(), X[list(c)], y, cv=folds).mean()))


def main():
    X = load.students()
    y = load.label(X)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, stratify=y, random_state=SEED)

    chosen = choose_questions(X_train, y_train, N_QUESTIONS)
    model = new_model().fit(X_train[chosen], y_train)
    adults = load.us_adults()

    # Simple rule for comparison: add up the chosen answers and use one cut-off.
    total = X_train[chosen].sum(axis=1)
    cut = max(range(4, 14), key=lambda c: accuracy_score(y_train, total >= c))

    # Repeat with 50 different splits, to show that one lucky split did not decide the result.
    repeated = []
    for seed in range(50):
        a, b, c, d = train_test_split(X[chosen], y, test_size=0.25, stratify=y, random_state=seed)
        s = scores(d, new_model().fit(a, c).predict(b))
        repeated.append([s["accuracy"], s["precision"], s["recall"]])

    results = {
        "questions": chosen,
        "unseen_students": scores(y_test, model.predict(X_test[chosen])),
        "average_of_50_splits": dict(zip(["accuracy", "precision", "recall"], np.mean(repeated, axis=0))),
        "unseen_us_adults": scores(load.label(adults), model.predict(adults[chosen])),
        "simple_rule": {
            "cut_off": cut,
            "unseen_students": scores(y_test, (X_test[chosen].sum(axis=1) >= cut).astype(int)),
            "unseen_us_adults": scores(load.label(adults), (adults[chosen].sum(axis=1) >= cut).astype(int)),
        },
    }
    (HERE / "metrics.json").write_text(json.dumps(results, indent=2))
    (HERE / "model.json").write_text(json.dumps({
        "questions": chosen, "weights": model.coef_[0].tolist(), "bias": float(model.intercept_[0])}, indent=2))

    print("Chosen questions:", ", ".join(chosen))
    for name in ("unseen_students", "average_of_50_splits", "unseen_us_adults"):
        s = results[name]
        print(f"{name:22} accuracy {s['accuracy']:.1%}  precision {s['precision']:.1%}  recall {s['recall']:.1%}")
    r = results["simple_rule"]["unseen_students"]
    print(f"{'simple rule, students':22} accuracy {r['accuracy']:.1%}  precision {r['precision']:.1%}  recall {r['recall']:.1%}")


if __name__ == "__main__":
    main()
