
import json
from types import SimpleNamespace
from unittest.mock import patch, MagicMock

import pytest

from backend.app.analysis.llm_extractor import (
    extract_requirements_with_llm,
    LLMExtractionError
)


def make_response(content):

    message = SimpleNamespace(content=content)

    choice = SimpleNamespace(message=message)

    return SimpleNamespace(choices=[choice])


def test_extracts_requirements():

    mock_data = {
        "requirements": [
            {
                "requirement": "Build an online store.",
                "evidence": "I need an online store.",
                "proposed_label": "Confirmed"
            },
            {
                "requirement": "Online payments.",
                "evidence": "Maybe add online payments.",
                "proposed_label": "Unclear"
            }
        ]
    }

    mock_client = MagicMock()

    mock_client.chat.completions.create.return_value = (
        make_response(json.dumps(mock_data))
    )

    with patch(
        "backend.app.analysis.llm_extractor.get_groq_client",
        return_value=mock_client
    ):

        result = extract_requirements_with_llm(
            "I need an online store. Maybe add online payments."
        )

    assert len(result) == 2
    assert result[0]["proposed_label"] == "Confirmed"
    assert result[1]["proposed_label"] == "Unclear"


def test_empty_request():

    result = extract_requirements_with_llm("")

    assert result == []


def test_empty_model_response():

    mock_client = MagicMock()

    mock_client.chat.completions.create.return_value = (
        make_response("")
    )

    with patch(
        "backend.app.analysis.llm_extractor.get_groq_client",
        return_value=mock_client
    ):

        with pytest.raises(LLMExtractionError):
            extract_requirements_with_llm("Build a website.")


def test_invalid_json_response():

    mock_client = MagicMock()

    mock_client.chat.completions.create.return_value = (
        make_response("This is not JSON")
    )

    with patch(
        "backend.app.analysis.llm_extractor.get_groq_client",
        return_value=mock_client
    ):

        with pytest.raises(LLMExtractionError):
            extract_requirements_with_llm("Build a website.")


def test_missing_requirements_field():

    mock_client = MagicMock()

    mock_client.chat.completions.create.return_value = (
        make_response('{"items": []}')
    )

    with patch(
        "backend.app.analysis.llm_extractor.get_groq_client",
        return_value=mock_client
    ):

        with pytest.raises(LLMExtractionError):
            extract_requirements_with_llm("Build a website.")


def test_invalid_label():

    mock_data = {
        "requirements": [
            {
                "requirement": "Build a website.",
                "evidence": "Build a website.",
                "proposed_label": "Missing"
            }
        ]
    }

    mock_client = MagicMock()

    mock_client.chat.completions.create.return_value = (
        make_response(json.dumps(mock_data))
    )

    with patch(
        "backend.app.analysis.llm_extractor.get_groq_client",
        return_value=mock_client
    ):

        with pytest.raises(LLMExtractionError):
            extract_requirements_with_llm("Build a website.")


def test_api_failure():

    mock_client = MagicMock()

    mock_client.chat.completions.create.side_effect = (
        Exception("API unavailable")
    )

    with patch(
        "backend.app.analysis.llm_extractor.get_groq_client",
        return_value=mock_client
    ):

        with pytest.raises(LLMExtractionError):
            extract_requirements_with_llm("Build a website.")
