"""The eight PHQ-8 symptom questions and how they are scored."""
QUESTIONS = {
    "q1": "Little interest or pleasure in doing things",
    "q2": "Feeling down, depressed or hopeless",
    "q3": "Trouble falling or staying asleep, or sleeping too much",
    "q4": "Feeling tired or having little energy",
    "q5": "Poor appetite or overeating",
    "q6": "Feeling bad about yourself, or that you have let yourself or your family down",
    "q7": "Trouble concentrating on things, such as reading or watching videos",
    "q8": "Moving or speaking noticeably slowly, or being much more restless than usual",
}
ANSWERS = ["Not at all", "Several days", "More than half the days", "Nearly every day"]  # 0 to 3
CUTOFF = 10  # a full score of 10 or more (out of 24) is the standard screening cut-off
