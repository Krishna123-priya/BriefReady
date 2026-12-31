
import json
import re

from backend.app.llm.groq_client import get_groq_client


SYSTEM_PROMPT = """
You are the requirement extraction engine for BriefReady.

Extract requirements from informal client project requests.

IMPORTANT RULES:

1. Extract every explicitly mentioned requirement.
2. Never invent requirements or assumptions.
3. Preserve the original meaning.
4. Every evidence field MUST be an exact substring of the
   original client request.
5. Extract explicit inclusions AND explicit exclusions.
6. Never ignore an exclusion just because it describes
   something the client does not want.
7. An explicit exclusion is Confirmed when the exclusion
   itself is clearly stated.
8. Classify uncertain, conditional or vague requirements
   as Unclear.
9. Do not turn an exclusion into a positive requirement.
10. Do not treat a possible future feature as Confirmed.
11. Extract separate requirements separately when possible.
12. Do not classify an unmentioned feature as a requirement.
13. If the client explicitly requests an action or feature,
    classify it as Confirmed even if the sentence is informal.

14. Examples of explicit requests include:
    browse courses, watch videos, track progress,
    upload content, manage content, register users,
    access enrolled courses and provide certificates.

15. Do not classify an explicit request as Unclear merely
    because it is expressed as a short phrase.

16. Statements such as "we haven't decided the payment
    methods" must remain Unclear, not Confirmed.

17. Extract the actual requested feature separately from
    the uncertainty about its configuration.
18. A requirement can be Confirmed even when its evidence
    is a noun phrase rather than a complete sentence.

19. For example, "The platform should support certificates
    after course completion" is a Confirmed requirement.

20. Do not classify an explicitly requested feature as
    Unclear just because its configuration details are
    unspecified.

21. Distinguish between a requested feature and an
    undecided implementation detail.
21. Explicitly stated features, content and actions must
    remain Confirmed when their meaning is clear.

22. Do not classify a requirement as Unclear merely because
    it lacks implementation details.

23. Statements about who will provide content are Confirmed
    when the responsible party is explicitly identified.

24. For example:
    "I will provide my resume and project images."
    means content provision is Confirmed.

25. Do not confuse a confirmed feature with an undecided
    implementation detail.

26. For example:
    "Recruiters should be able to contact me."
    means contact functionality is Confirmed, while the
    contact method may remain Unclear.

27. Extract each distinct feature from a sentence separately.
    Do not merge multiple explicitly requested features into
    one vague requirement.

28. Never downgrade an explicit positive requirement to
    Unclear solely because other project details are missing.
Examples:
29. Explicit portfolio sections and content categories
    must be Confirmed when directly requested.

30. For example:
    "It should showcase my projects and skills."
    contains two separate Confirmed requirements:
    "Showcase projects" and "Showcase skills".

31. Do not classify skills, projects, resume or other
    explicitly requested portfolio content as Unclear
    merely because their exact presentation is undecided.
    
Request:
"Build a website. Do not include social login."

Output:
{
  "requirements": [
    {
      "requirement": "Build a website",
      "evidence": "Build a website.",
      "proposed_label": "Confirmed"
    },
    {
      "requirement": "Social login",
      "evidence": "Do not include social login.",
      "proposed_label": "Confirmed"
    }
  ]
}

Request:
"We may need a mobile application later."

Output:
{
  "requirements": [
    {
      "requirement": "Mobile application",
      "evidence": "We may need a mobile application later.",
      "proposed_label": "Unclear"
    }
  ]
}

Return ONLY valid JSON using this structure:

{
  "requirements": [
    {
      "requirement": "Short description",
      "evidence": "Exact text from original request",
      "proposed_label": "Confirmed"
    }
  ]
}

Do not include Markdown or explanations outside the JSON.
"""


class LLMExtractionError(Exception):
    pass


# Deterministic backup for explicit exclusions.
EXCLUSION_CUE_PATTERN = re.compile(
    r"\b(?:"
    r"do not include|"
    r"don't include|"
    r"does not require|"
    r"doesn't require|"
    r"is not required|"
    r"are not required|"
    r"is not needed|"
    r"are not needed|"
    r"not required|"
    r"not needed|"
    r"without|"
    r"exclude|"
    r"avoid|"
    r"no"
    r")\b",
    re.IGNORECASE
)


def extract_exclusions_from_text(request_text: str):
    """
    Find explicit exclusion sentences directly in the
    original request so that an LLM omission does not
    silently remove a client exclusion.
    """

    sentences = re.split(
        r"(?<=[.!?])\s+",
        request_text.strip()
    )

    exclusions = []

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        if EXCLUSION_CUE_PATTERN.search(sentence):
            exclusions.append({
                "requirement": sentence,
                "evidence": sentence,
                "proposed_label": "Confirmed"
            })

    return exclusions


def extract_requirements_with_llm(request_text: str):

    if not request_text or not request_text.strip():
        return []

    try:
        client = get_groq_client()

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": (
                        "Extract all requirements, including "
                        "explicit exclusions, from this request:\n\n"
                        + request_text
                    )
                }
            ],
            temperature=0,
            max_completion_tokens=2000,
            response_format={"type": "json_object"}
        )

        content = response.choices[0].message.content

        if not content:
            raise LLMExtractionError(
                "The model returned an empty response."
            )

        data = json.loads(content)

        if not isinstance(data, dict):
            raise LLMExtractionError(
                "The model response must be a JSON object."
            )

        candidates = data.get("requirements")

        if not isinstance(candidates, list):
            raise LLMExtractionError(
                "The response must contain a requirements list."
            )

        for candidate in candidates:

            if not isinstance(candidate, dict):
                raise LLMExtractionError(
                    "Each requirement must be a JSON object."
                )

            required_fields = [
                "requirement",
                "evidence",
                "proposed_label"
            ]

            if not all(
                isinstance(candidate.get(field), str)
                and candidate[field].strip()
                for field in required_fields
            ):
                raise LLMExtractionError(
                    "A requirement is missing valid fields."
                )

            if candidate["proposed_label"] not in [
                "Confirmed",
                "Unclear"
            ]:
                raise LLMExtractionError(
                    "The model returned an unsupported label."
                )

        # Add explicit exclusions that the LLM may have missed.
        existing_evidence = {
            candidate["evidence"]
            for candidate in candidates
        }

        deterministic_exclusions = extract_exclusions_from_text(
            request_text
        )

        for exclusion in deterministic_exclusions:

            if exclusion["evidence"] not in existing_evidence:
                candidates.append(exclusion)

        return candidates

    except LLMExtractionError:
        raise

    except json.JSONDecodeError as error:
        raise LLMExtractionError(
            "The model returned invalid JSON."
        ) from error

    except Exception as error:
        raise LLMExtractionError(
            f"LLM extraction failed: {error}"
        ) from error
