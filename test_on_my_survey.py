"""Test the saved model on your own survey, which it has never seen.

Run: python test_on_my_survey.py data/my_survey.csv
Do not retrain or change the model afterwards and report the same responses again.
"""
import sys

import load
from model import MODEL, probability
from train import scores

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python test_on_my_survey.py YOUR_FILE.csv")
    people = load.own_survey(sys.argv[1])
    if people.empty:
        raise SystemExit("No complete responses found.")
    predicted = people[MODEL["questions"]].apply(lambda r: int(probability(r) >= 0.5), axis=1)
    s = scores(load.label(people), predicted)
    print(f"Complete responses: {s['people']}")
    print(f"Accuracy {s['accuracy']:.1%}  Precision {s['precision']:.1%}  Recall {s['recall']:.1%}")
    print("Confusion matrix [actual below, actual above] x [predicted below, predicted above]:", s["confusion"])
    if s["people"] < 100:
        print("With fewer than 100 responses these numbers can move a lot. Always report the count.")
