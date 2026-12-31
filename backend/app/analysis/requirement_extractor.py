
import re


def extract_candidate_requirements(request_text: str):
    """
    Initial rule-based requirement extractor.

    This is a prototype. Later, an LLM will identify
    requirements more intelligently.
    """

    sentences = re.split(
        r"(?<=[.!?])\s+",
        request_text.strip()
    )

    candidates = []

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        candidates.append({
            "requirement": sentence,
            "evidence": sentence,
            "proposed_label": "Unclear"
        })

    return candidates
