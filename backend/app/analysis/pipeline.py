
from backend.app.analysis.requirement_extractor import (
    extract_candidate_requirements
)

from backend.app.analysis.llm_extractor import (
    extract_requirements_with_llm,
    LLMExtractionError
)

from backend.app.analysis.classifier import classify_candidate

from backend.app.analysis.project_detector import (
    detect_project_type
)

from backend.app.analysis.missing_detector import (
    detect_missing_requirements
)

from backend.app.analysis.question_generator import (
    generate_clarification_questions
)

from backend.app.generation.brief_generator import (
    generate_project_brief
)

from backend.app.validation.evidence_checker import (
    validate_evidence
)

from backend.app.validation.contradiction_checker import (
    detect_contradictions
)


def analyze_request(request_text: str):

    project_type = detect_project_type(request_text)

    extraction_source = "llm"

    # Step 1: Extract requirements using Groq.
    # If the LLM fails, use the rule-based fallback.
    try:
        candidates = extract_requirements_with_llm(request_text)

    except LLMExtractionError:
        candidates = extract_candidate_requirements(request_text)
        extraction_source = "rule_based_fallback"

    requirements = []

    # Step 2: Validate each extracted requirement.
    for candidate in candidates:

        evidence = candidate["evidence"]
        requirement = candidate["requirement"]
        proposed_label = candidate["proposed_label"]

        validation = validate_evidence(
            original_request=request_text,
            evidence=evidence,
            proposed_label=proposed_label
        )

        # A candidate cannot remain Confirmed if
        # deterministic evidence validation fails.
        if (
            proposed_label == "Confirmed"
            and not validation["eligible_for_confirmed"]
        ):
            proposed_label = "Unclear"

        # Apply conservative rule-based review.
        rule_label = classify_candidate( requirement,evidence)

        if rule_label == "Unclear":
            proposed_label = "Unclear"

            # Keep validation consistent with the final classification.
            if validation["eligible_for_confirmed"]:
                validation["eligible_for_confirmed"] = False
                validation["reasons"].append(
                    "Rule-based review found vague or insufficiently specific wording."
                )

        requirements.append({
            "requirement": requirement,
            "evidence": evidence,
            "proposed_label": proposed_label,
            "polarity": validation["polarity"],
            "validation": validation
        })

    # Step 3: Detect potential contradictions.
    contradictions = detect_contradictions(request_text)

    # Step 4: Detect missing decisions.
    missing_requirements = detect_missing_requirements(
        request_text,
        project_type
    )

    # Step 5: Generate clarification questions.
    clarification_questions = generate_clarification_questions(
        missing_requirements,
        project_type
    )

    # Step 6: Generate the editable project brief.
    editable_brief = generate_project_brief(
        request_text=request_text,
        project_type=project_type,
        requirements=requirements,
        missing_requirements=missing_requirements,
        clarification_questions=clarification_questions,
        contradictions=contradictions
    )

    return {
        "project_type": project_type,
        "extraction_source": extraction_source,
        "requirements": requirements,
        "contradictions": contradictions,
        "missing_requirements": missing_requirements,
        "clarification_questions": clarification_questions,
        "editable_brief": editable_brief
    }
