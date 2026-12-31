
import re


UNCERTAINTY_PATTERNS = [
    r"\bmaybe\b",
    r"\bmight\b",
    r"\bmay\b",
    r"\bpossibly\b",
    r"\bprobably\b",
    r"\bcould\b",
    r"\bperhaps\b",
    r"\bnot sure\b",
    r"\bif needed\b",
    r"\bdepending on\b",
]

EXCLUSION_PATTERNS = [
    r"\bnot required\b",
    r"\bnot needed\b",
    r"\bdo not include\b",
    r"\bdon't include\b",
    r"\bwithout\b",
    r"\bexclude\b",
    r"\bavoid\b",
]


def validate_evidence(
    original_request: str,
    evidence: str,
    proposed_label: str
):
    result = {
        "evidence_exists": False,
        "uncertainty_detected": False,
        "exclusion_detected": False,
        "polarity": "include",
        "eligible_for_confirmed": False,
        "reasons": []
    }

    # Check whether evidence is present
    if not evidence or not evidence.strip():
        result["reasons"].append("Evidence is missing.")
        return result

    # Verify exact evidence against original request
    if evidence not in original_request:
        result["reasons"].append(
            "Evidence does not exactly match the original request."
        )
        return result

    result["evidence_exists"] = True
    evidence_lower = evidence.lower()

    # Detect uncertainty
    for pattern in UNCERTAINTY_PATTERNS:
        if re.search(pattern, evidence_lower):
            result["uncertainty_detected"] = True
            result["reasons"].append(
                f"Uncertainty detected: {pattern}"
            )

    # Detect explicit exclusions
    for pattern in EXCLUSION_PATTERNS:
        if re.search(pattern, evidence_lower):
            result["exclusion_detected"] = True
            result["polarity"] = "exclude"
            result["reasons"].append(
                f"Explicit exclusion detected: {pattern}"
            )

    # Only Confirmed candidates can pass this check
    if proposed_label != "Confirmed":
        result["reasons"].append(
            "Candidate was not proposed as Confirmed."
        )
        return result

    # Uncertainty blocks Confirmed
    if result["uncertainty_detected"]:
        result["reasons"].append(
            "Uncertain statements cannot be Confirmed."
        )
        return result

    # Evidence passed initial checks
    result["eligible_for_confirmed"] = True

    if result["exclusion_detected"]:
        result["reasons"].append(
            "Explicit exclusion is eligible for Confirmed with exclude polarity."
        )
    else:
        result["reasons"].append(
            "Evidence passed initial deterministic checks."
        )

    return result
