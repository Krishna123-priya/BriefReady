import pytest
from pydantic import ValidationError

from backend.app.schemas import (
    Requirement,
    ClientQuestion,
    AnalysisRequest,
)


def test_valid_analysis_request():
    request = AnalysisRequest(
        request_text="Build an e-commerce website"
    )

    assert request.request_text == "Build an e-commerce website"


def test_reject_short_request():
    with pytest.raises(ValidationError):
        AnalysisRequest(request_text="Hi")


def test_confirmed_requirement():
    requirement = Requirement(
        requirement="User registration",
        label="Confirmed",
        polarity="include",
        evidence="Users must register",
        reason="Explicitly requested by the client"
    )

    assert requirement.label == "Confirmed"
    assert requirement.polarity == "include"


def test_client_question():
    question = ClientQuestion(
        question="Which payment provider should be used?",
        priority="High",
        reason="The payment provider is not specified."
    )

    assert question.priority == "High"