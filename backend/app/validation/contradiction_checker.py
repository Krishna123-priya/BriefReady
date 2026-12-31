
import re


TOPICS = {
    "payment": {
        "positive": [
            r"\bpayment integration\b",
            r"\bonline payments?\b",
            r"\bpayment gateway\b",
            r"\bpayments?\b",
        ],
        "negative": [
            r"\bpayment integration is not required\b",
            r"\bpayments? (?:are|is) not required\b",
            r"\bpayment integration is not needed\b",
            r"\bdo not include payment integration\b",
            r"\bdon't include payment integration\b",
            r"\bno payment integration\b",
        ],
    },
    "login": {
        "positive": [
            r"\busers? must log ?in\b",
            r"\blog ?in is required\b",
            r"\bauthentication is required\b",
            r"\busers? must authenticate\b",
        ],
        "negative": [
            r"\blog ?in is not required\b",
            r"\bno log ?in\b",
            r"\bwithout log ?in\b",
            r"\bauthentication is not required\b",
        ],
    },
    "mobile_app": {
        "positive": [
            r"\bbuild a mobile application\b",
            r"\bbuild a mobile app\b",
            r"\bmobile application is required\b",
            r"\bmobile app is required\b",
        ],
        "negative": [
            r"\bno mobile app\b",
            r"\bno mobile application\b",
            r"\bmobile app is not required\b",
            r"\bmobile application is not required\b",
        ],
    },
    "admin_dashboard": {
        "positive": [
            r"\bbuild an? admin dashboard\b",
            r"\badmin dashboard is required\b",
            r"\badmin panel is required\b",
        ],
        "negative": [
            r"\bno admin dashboard\b",
            r"\badmin dashboard is not required\b",
            r"\bno admin panel\b",
            r"\badmin panel is not required\b",
        ],
    },
}


def detect_contradictions(request_text: str):
    text = request_text.lower()
    sentences = re.split(r"(?<=[.!?])\s+", text)

    conflicts = []

    for topic, patterns in TOPICS.items():
        positive_evidence = []
        negative_evidence = []

        for sentence in sentences:
            is_negative = any(
                re.search(pattern, sentence)
                for pattern in patterns["negative"]
            )

            is_positive = any(
                re.search(pattern, sentence)
                for pattern in patterns["positive"]
            )

            # Do not count an explicit exclusion as positive evidence.
            if is_negative:
                negative_evidence.append(sentence.strip())
            elif is_positive:
                positive_evidence.append(sentence.strip())

        if positive_evidence and negative_evidence:
            conflicts.append({
                "topic": topic,
                "positive_evidence": positive_evidence[0],
                "negative_evidence": negative_evidence[0],
                "message": (
                    f"Potential contradiction detected for {topic}."
                )
            })

    return conflicts
