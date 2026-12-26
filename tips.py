"""Short general tips shown under the result. They are not treatment."""
TIPS = {
    "q1": ("Enjoying things less", "Pick one small thing you used to like and do it for 10 minutes, even if you don't feel like it at first."),
    "q2": ("Feeling low", "Tell one person you trust how your week has really been. You don't have to explain everything."),
    "q3": ("Sleep", "Wake up at the same time every day, stop caffeine after lunch, and keep your phone away from your bed."),
    "q4": ("Low energy", "Get some daylight and a short walk, and take real breaks. If the tiredness lasts, a doctor can check for physical causes."),
    "q6": ("Being hard on yourself", "Ask what you would say to a friend in your place. One bad result or rejection doesn't define you."),
    "q8": ("Feeling slowed down or restless", "Try slow breathing or a gentle stretch for a few minutes. If other people have noticed it, tell a doctor."),
}
GENERAL = [
    "Keep regular times for sleep, meals and breaks, especially during exams or placements.",
    "Stay in touch with friends or family, even with a short message.",
    "Break big tasks into small ones and finish one at a time.",
]


def choose(answers: dict[str, int], limit: int = 3) -> list[tuple[str, str]]:
    """Return tips for the problems that bothered the person most (answers are 0 to 3)."""
    ranked = sorted((q for q in answers if answers[q] > 0 and q in TIPS), key=lambda q: -answers[q])
    return [TIPS[q] for q in ranked[:limit]]
