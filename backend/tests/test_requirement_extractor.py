
from backend.app.analysis.requirement_extractor import (
    extract_candidate_requirements
)


def test_extract_multiple_sentences():
    text = (
        "Build an e-commerce website. "
        "Users must register. "
        "We may need a payment gateway."
    )

    result = extract_candidate_requirements(text)

    assert len(result) == 3


def test_evidence_is_preserved():
    text = "Users must register before checkout."

    result = extract_candidate_requirements(text)

    assert result[0]["evidence"] == text


def test_empty_request():
    result = extract_candidate_requirements("")

    assert result == []


def test_whitespace_request():
    result = extract_candidate_requirements("   ")

    assert result == []
