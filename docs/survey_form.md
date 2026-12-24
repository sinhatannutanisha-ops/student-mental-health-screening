# Survey form (copy into Google Forms)

**Before you start:** ask your project guide or department whether you need ethics approval. Get it before collecting any answers.

## Settings
- Turn **off** "Collect email addresses"
- Don't ask for name, register number, phone or email
- Aim for at least 100 responses, from more than your close friends

## Title
Student Wellbeing Survey (anonymous, 2 minutes)

## Description
> I'm a final-year student at SRMIST. This anonymous survey is for my project on short wellbeing questionnaires. Taking part is your choice, and you can stop at any time before submitting. No names or emails are collected, and results are only reported as totals.
>
> This isn't a diagnosis, and nobody will contact you about your answers. If you're having a hard time, please reach out: Tele-MANAS is free, 24x7, on **14416**. In an emergency, call **112**.

## Question 1 (required, one choice)
I am 18 or older and I agree to take part.
- Yes
- No → send to "Submit form"

## Questions 2 to 9 (required, one choice each)
Start each section with: **Over the last two weeks, how often have you been bothered by the following?**

Choices for every question, spelled exactly like this:
- Not at all
- Several days
- More than half the days
- Nearly every day

Copy each question exactly:
1. Little interest or pleasure in doing things
2. Feeling down, depressed or hopeless
3. Trouble falling or staying asleep, or sleeping too much
4. Feeling tired or having little energy
5. Poor appetite or overeating
6. Feeling bad about yourself, or that you have let yourself or your family down
7. Trouble concentrating on things, such as reading or watching videos
8. Moving or speaking noticeably slowly, or being much more restless than usual

The ninth PHQ-9 question, about self-harm, is left out on purpose: an anonymous survey can't follow up with someone who needs help.

## Confirmation message
> Thank you. If any of these questions brought up something difficult, please talk to someone you trust, your college counsellor, or Tele-MANAS on 14416.

## Testing the model on the responses
1. In Google Forms, open **Responses → More → Download responses (.csv)**.
2. Save the file as `data/my_survey.csv`.
3. Run `python test_on_my_survey.py data/my_survey.csv` **once**, and report whatever it shows, with the number of responses.
4. Never upload the responses to GitHub.
