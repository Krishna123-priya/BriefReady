
from backend.app.analysis.question_generator import (
    generate_clarification_questions
)


def test_generates_payment_question():
    missing = [
        {"requirement": "Payment gateway / provider selection", "status": "Missing"}
    ]

    result = generate_clarification_questions(
        missing,
        "ecommerce"
    )

    assert len(result) == 1
    assert "payment" in result[0]["question"].lower()


def test_generates_multiple_questions():
    missing = [
        {"requirement": "Payment gateway / provider selection", "status": "Missing"},
        {"requirement": "Shipping and delivery", "status": "Missing"}
    ]

    result = generate_clarification_questions(
        missing,
        "ecommerce"
    )

    assert len(result) == 2


def test_question_contains_priority():
    missing = [
        {"requirement": "User authentication", "status": "Missing"}
    ]

    result = generate_clarification_questions(
        missing,
        "ecommerce"
    )

    assert result[0]["priority"] == "High"


def test_unknown_requirement_is_skipped():
    missing = [
        {"requirement": "Unknown feature", "status": "Missing"}
    ]

    result = generate_clarification_questions(
        missing,
        "ecommerce"
    )

    assert result == []


def test_unknown_project_type():
    missing = [
        {"requirement": "Payment gateway / provider selection", "status": "Missing"}
    ]

    result = generate_clarification_questions(
        missing,
        "unknown"
    )

    assert result == []


def test_empty_missing_list():
    result = generate_clarification_questions(
        [],
        "ecommerce"
    )

    assert result == []
