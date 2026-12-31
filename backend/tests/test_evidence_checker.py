
from backend.app.validation.evidence_checker import validate_evidence


def test_explicit_requirement():
    result = validate_evidence(
        "Users must register before checkout.",
        "Users must register before checkout.",
        "Confirmed"
    )

    assert result["evidence_exists"] is True
    assert result["eligible_for_confirmed"] is True


def test_uncertain_requirement():
    result = validate_evidence(
        "We may need a payment gateway.",
        "We may need a payment gateway.",
        "Confirmed"
    )

    assert result["uncertainty_detected"] is True
    assert result["eligible_for_confirmed"] is False


def test_negated_requirement():
    result = validate_evidence(
        "Payment integration is not required.",
        "Payment integration is not required.",
        "Confirmed"
    )

    assert result["exclusion_detected"] is True
    assert result["polarity"] == "exclude"
    assert result["eligible_for_confirmed"] is True


def test_fabricated_evidence():
    result = validate_evidence(
        "Build a shopping website.",
        "Include online payment integration.",
        "Confirmed"
    )

    assert result["evidence_exists"] is False
    assert result["eligible_for_confirmed"] is False


def test_unclear_candidate():
    result = validate_evidence(
        "Build a modern website.",
        "Build a modern website.",
        "Unclear"
    )

    assert result["eligible_for_confirmed"] is False


def test_explicit_exclusion():
    result = validate_evidence(
        "Payment integration is not required.",
        "Payment integration is not required.",
        "Confirmed"
    )

    assert result["evidence_exists"] is True
    assert result["exclusion_detected"] is True
    assert result["polarity"] == "exclude"
    assert result["eligible_for_confirmed"] is True


def test_uncertain_exclusion():
    result = validate_evidence(
        "Payment integration may not be required.",
        "Payment integration may not be required.",
        "Confirmed"
    )

    assert result["uncertainty_detected"] is True
    assert result["eligible_for_confirmed"] is False
