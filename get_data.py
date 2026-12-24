"""Download the two public datasets into data/. Run once: python get_data.py"""
from pathlib import Path
from urllib.request import urlopen

BASE = "https://raw.githubusercontent.com/"
FILES = {
    "students.csv": BASE + "k-a-tha/Student-Mental-Health-Prediction/main/Depression%20Data.csv",
    "us_adults.csv": BASE + "IsabelMendezG/PHQ9_FuzzyLogicResults/main/PHQ9_Results.csv",
}

if __name__ == "__main__":
    folder = Path(__file__).parent / "data"
    folder.mkdir(exist_ok=True)
    for name, url in FILES.items():
        (folder / name).write_bytes(urlopen(url, timeout=60).read())
        print("Saved", folder / name)
