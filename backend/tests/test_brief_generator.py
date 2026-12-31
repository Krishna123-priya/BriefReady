
from backend.app.generation.brief_generator import (
    generate_project_brief
)


def test_generates_project_overview():

    result = generate_project_brief(
        "Build an e-commerce website.",
        "ecommerce",
        [],
        [],
        [],
        []
    )

    assert result["project_overview"]["project_type"] == "ecommerce"


def test_preserves_original_request():

    text = "Build an e-commerce website."

    result = generate_project_brief(
        text,
        "ecommerce",
        [],
        [],
        [],
        []
    )

    assert result["project_overview"]["original_request"] == text


def test_separates_confirmed_requirements():

    requirements = [
        {
            "requirement": "Build a website.",
            "evidence": "Build a website.",
            "proposed_label": "Confirmed",
            "polarity": "include"
        }
    ]

    result = generate_project_brief(
        "Build a website.",
        "unknown",
        requirements,
        [],
        [],
        []
    )

    assert len(result["confirmed_requirements"]) == 1


def test_separates_excluded_requirements():

    requirements = [
        {
            "requirement": "Do not include payment.",
            "evidence": "Do not include payment.",
            "proposed_label": "Confirmed",
            "polarity": "exclude"
        }
    ]

    result = generate_project_brief(
        "Do not include payment.",
        "unknown",
        requirements,
        [],
        [],
        []
    )

    assert len(result["excluded_requirements"]) == 1
    assert result["confirmed_requirements"] == []


def test_separates_unclear_requirements():

    requirements = [
        {
            "requirement": "Maybe add a payment gateway.",
            "evidence": "Maybe add a payment gateway.",
            "proposed_label": "Unclear",
            "polarity": "include"
        }
    ]

    result = generate_project_brief(
        "Maybe add a payment gateway.",
        "unknown",
        requirements,
        [],
        [],
        []
    )

    assert len(result["unclear_requirements"]) == 1


def test_includes_missing_decisions():

    missing = [
        {"requirement": "Payment gateway"}
    ]

    result = generate_project_brief(
        "Build an e-commerce website.",
        "ecommerce",
        [],
        missing,
        [],
        []
    )

    assert "Payment gateway" in result["missing_decisions"]


def test_includes_clarification_questions():

    questions = [
        {"question": "Which payment gateway should be used?"}
    ]

    result = generate_project_brief(
        "Build an e-commerce website.",
        "ecommerce",
        [],
        [],
        questions,
        []
    )

    assert len(result["clarification_questions"]) == 1


def test_includes_contradictions():

    contradictions = [
        {"message": "Potential contradiction detected for payment."}
    ]

    result = generate_project_brief(
        "Build an e-commerce website.",
        "ecommerce",
        [],
        [],
        [],
        contradictions
    )

    assert len(result["potential_contradictions"]) == 1


def test_empty_inputs():

    result = generate_project_brief(
        "",
        "unknown",
        [],
        [],
        [],
        []
    )

    assert result["confirmed_requirements"] == []
    assert result["excluded_requirements"] == []
    assert result["unclear_requirements"] == []
    assert result["missing_decisions"] == []
