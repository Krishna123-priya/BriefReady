
import pytest

from backend.app.analysis import pipeline
from backend.app.analysis.requirement_extractor import (
    extract_candidate_requirements
)
from backend.app.analysis.classifier import classify_candidate


@pytest.fixture(autouse=True)
def mock_llm_extractor(monkeypatch):

    def fake_extractor(request_text):
        candidates = extract_candidate_requirements(request_text)

        for candidate in candidates:
            candidate["proposed_label"] = classify_candidate(
                candidate["evidence"]
            )

        return candidates

    monkeypatch.setattr(
        pipeline,
        "extract_requirements_with_llm",
        fake_extractor
    )


def test_pipeline_extracts_requirements():
    text = (
        "Build an e-commerce website. "
        "Users must register. "
        "We may need a payment gateway."
    )

    result = pipeline.analyze_request(text)

    assert len(result["requirements"]) == 3


def test_pipeline_preserves_original_evidence():
    text = "Users must register before checkout."

    result = pipeline.analyze_request(text)

    assert result["requirements"][0]["evidence"] == text


def test_pipeline_returns_contradictions():
    text = (
        "Build an e-commerce website. "
        "Payment integration is required. "
        "Payment integration is not required."
    )

    result = pipeline.analyze_request(text)

    assert len(result["contradictions"]) > 0


def test_pipeline_handles_empty_request():
    result = pipeline.analyze_request("")

    assert result["requirements"] == []
    assert result["contradictions"] == []
    assert result["missing_requirements"] == []
    assert result["project_type"] == "unknown"
    assert result["clarification_questions"] == []


def test_pipeline_classifies_explicit_requirements():
    text = (
        "Build an e-commerce website. "
        "Users must register."
    )

    result = pipeline.analyze_request(text)

    assert result["requirements"][0]["proposed_label"] == "Confirmed"
    assert result["requirements"][1]["proposed_label"] == "Confirmed"


def test_pipeline_classifies_uncertain_requirements():
    text = "We may need a payment gateway."

    result = pipeline.analyze_request(text)

    assert result["requirements"][0]["proposed_label"] == "Unclear"


def test_pipeline_detects_exclusion_polarity():
    text = "Do not include payment integration."

    result = pipeline.analyze_request(text)

    requirement = result["requirements"][0]

    assert requirement["proposed_label"] == "Confirmed"
    assert requirement["polarity"] == "exclude"


def test_pipeline_keeps_positive_polarity():
    text = "Build an e-commerce website."

    result = pipeline.analyze_request(text)

    requirement = result["requirements"][0]

    assert requirement["proposed_label"] == "Confirmed"
    assert requirement["polarity"] == "include"


def test_pipeline_detects_missing_requirements():
    text = "Build an e-commerce website."

    result = pipeline.analyze_request(text)

    names = [
        item["requirement"]
        for item in result["missing_requirements"]
    ]

    assert "Payment gateway / provider selection" in names
    assert "Shipping and delivery" in names


def test_pipeline_does_not_flag_mentioned_features_as_missing():
    text = (
        "Build an e-commerce website with payment, "
        "shipping, refunds, admin dashboard and login."
    )

    result = pipeline.analyze_request(text)

    
    names = [
        item["requirement"]
        for item in result["missing_requirements"]
    ]

    assert "Payment gateway / provider selection" not in names
    assert "Shipping and delivery" not in names
    assert "Return and refund policy" not in names
    assert "Admin dashboard" not in names
    assert "User authentication" not in names



def test_pipeline_returns_all_sections():
    result = pipeline.analyze_request(
        "Build an e-commerce website."
    )

    assert "requirements" in result
    assert "contradictions" in result
    assert "missing_requirements" in result
    assert "project_type" in result
    assert "clarification_questions" in result


def test_pipeline_detects_portfolio_type():
    result = pipeline.analyze_request(
        "Build a developer portfolio website."
    )

    assert result["project_type"] == "portfolio"

    names = [
        item["requirement"]
        for item in result["missing_requirements"]
    ]

    assert "Projects section" in names


def test_pipeline_generates_clarification_questions():
    result = pipeline.analyze_request(
        "Build an e-commerce website."
    )

    assert len(result["clarification_questions"]) > 0

    questions = [
        item["question"].lower()
        for item in result["clarification_questions"]
    ]

    assert any("payment" in question for question in questions)


def test_pipeline_returns_question_priorities():
    result = pipeline.analyze_request(
        "Build an e-commerce website."
    )

    for question in result["clarification_questions"]:
        assert question["priority"] in [
            "High",
            "Medium",
            "Low"
        ]


def test_pipeline_generates_editable_brief():
    result = pipeline.analyze_request(
        "Build an e-commerce website."
    )

    assert "editable_brief" in result

    brief = result["editable_brief"]

    assert "project_overview" in brief
    assert "confirmed_requirements" in brief
    assert "excluded_requirements" in brief
    assert "unclear_requirements" in brief
    assert "missing_decisions" in brief
    assert "clarification_questions" in brief


def test_brief_preserves_original_request():
    text = "Build a developer portfolio website."

    result = pipeline.analyze_request(text)

    assert (
        result["editable_brief"]["project_overview"]["original_request"]
        == text
    )


def test_pipeline_reports_llm_extraction_source():
    result = pipeline.analyze_request(
        "Build an e-commerce website."
    )

    assert result["extraction_source"] == "llm"

def test_pipeline_marks_vague_requirement_as_not_eligible():
    text = "The design should be modern and user-friendly."

    result = pipeline.analyze_request(text)

    requirement = result["requirements"][0]

    assert requirement["proposed_label"] == "Unclear"
    assert requirement["validation"]["eligible_for_confirmed"] is False
