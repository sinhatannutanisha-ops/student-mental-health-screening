"""Six-question wellbeing check. Nothing is saved or sent anywhere."""
import json
from pathlib import Path

import pandas as pd
import streamlit as st

from model import MODEL, probability
from questions import ANSWERS, QUESTIONS
from tips import GENERAL, choose

st.set_page_config(page_title="Student Wellbeing Check", page_icon="🌱")
st.title("Student Wellbeing Check")
st.write("Six short questions that estimate the result of a standard eight-question depression screening form (PHQ-8).")
st.info("This is a student project, not a diagnosis. If you're struggling, you can call **Tele-MANAS on 14416**, "
        "a free 24x7 mental health helpline in India. In an emergency, call **112**. You don't need a score to ask for help.")

check, results = st.tabs(["Take the check", "How it was tested"])

with check:
    with st.form("check"):
        st.write("**Over the last two weeks, how often have you been bothered by:**")
        answers = {q: st.radio(QUESTIONS[q], ANSWERS, index=None, horizontal=True, key=q) for q in MODEL["questions"]}
        sent = st.form_submit_button("See my result", type="primary")
    if sent:
        if None in answers.values():
            st.warning("Please answer all six questions.")
        else:
            scores = {q: ANSWERS.index(a) for q, a in answers.items()}
            chance = probability(scores)
            if chance >= 0.5:
                st.subheader("Your result: it may help to talk to someone")
                st.warning("Your answers are similar to those of people who score above the screening cut-off. That doesn't mean you "
                         "have depression, but it's a good reason to talk to a counsellor, a doctor or someone you trust. "
                         "Your college counselling centre or Tele-MANAS (14416) is a good place to start.")
            else:
                st.subheader("Your result: below the screening cut-off")
                st.info("A short form can miss things. If you don't feel like yourself, or this has been going on for a while, "
                         "it's still worth talking to someone.")
            sure = max(chance, 1 - chance)
            st.caption("The model is " + ("fairly sure" if sure >= 0.9 else "not very sure") +
                       " that the full form would give the same result. Your answers are not saved.")
            st.caption("The questions and the cut-off of 10 come from the PHQ-8, a screening form developed and tested by medical "
                       "researchers (Kroenke et al., Journal of Affective Disorders, 2009). This six-question version is a student "
                       "project and has not been reviewed by doctors.")
            st.subheader("Small things that may help")
            if chance >= 0.5:
                st.write("Try these alongside talking to someone, not instead of it.")
            for title, tip in choose(scores):
                st.markdown(f"- **{title}:** {tip}")
            for tip in GENERAL:
                st.markdown(f"- {tip}")
            st.write("If things don't get better in two weeks, or get worse, speak to a doctor or counsellor. "
                     "If you ever feel unsafe, call **112** or **Tele-MANAS (14416)** right away.")

with results:
    m = json.loads((Path(__file__).parent / "metrics.json").read_text())
    average, students, adults = m["average_of_50_splits"], m["unseen_students"], m["unseen_us_adults"]
    rule = m["simple_rule"]["unseen_students"]
    rows = [("Students, average of 50 random splits", average), (f"{students['people']} students kept for testing", students),
            (f"{adults['people']:,} US adults from a different survey", adults), ("Simple points rule, same test students", rule)]
    st.table(pd.DataFrame([{"Tested on": n, "Accuracy": f"{s['accuracy']:.1%}", "Precision": f"{s['precision']:.1%}",
                            "Recall": f"{s['recall']:.1%}"} for n, s in rows]).set_index("Tested on"))
    st.markdown(f"""
- **What is predicted:** whether the full eight-question score reaches 10, the usual screening cut-off.
- **Why the scores are high:** six of the eight answers are already known, so the model only has to estimate the other two.
- **US adults:** only about 9% were above the cut-off, so always saying "below" would already be
  {adults['always_guess_common_answer']:.0%} accurate. Precision and recall matter more there.
- **Simple rule:** adding up the six answers works about as well as the model.
""")
