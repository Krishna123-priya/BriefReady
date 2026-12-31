
def generate_project_brief(
    request_text: str,
    project_type: str,
    requirements: list,
    missing_requirements: list,
    clarification_questions: list,
    contradictions: list
):

    confirmed = [
        item for item in requirements
        if (
            item["proposed_label"] == "Confirmed"
            and item["polarity"] == "include"
        )
    ]

    excluded = [
        item for item in requirements
        if (
            item["proposed_label"] == "Confirmed"
            and item["polarity"] == "exclude"
        )
    ]

    unclear = [
        item for item in requirements
        if item["proposed_label"] == "Unclear"
    ]

    brief = {
        "project_overview": {
            "project_type": project_type,
            "original_request": request_text
        },

        "confirmed_requirements": [
            {
                "requirement": item["requirement"],
                "evidence": item["evidence"]
            }
            for item in confirmed
        ],

        "excluded_requirements": [
            {
                "requirement": item["requirement"],
                "evidence": item["evidence"]
            }
            for item in excluded
        ],

        "unclear_requirements": [
            {
                "requirement": item["requirement"],
                "evidence": item["evidence"]
            }
            for item in unclear
        ],

        "missing_decisions": [
            item["requirement"]
            for item in missing_requirements
        ],

        "clarification_questions": [
            item["question"]
            for item in clarification_questions
        ],

        "potential_contradictions": [
            item["message"]
            for item in contradictions
        ]
    }

    return brief
