from backend.app.analysis.classifier import classify_candidate


def test_explicit_requirement():
    assert classify_candidate(
        "Build an e-commerce website."
    ) == "Confirmed"


def test_mandatory_requirement():
    assert classify_candidate(
        "Users must register."
    ) == "Confirmed"


def test_uncertain_requirement():
    assert classify_candidate(
        "We may need a payment gateway."
    ) == "Unclear"


def test_vague_requirement():
    assert classify_candidate(
        "Create a modern website."
    ) == "Unclear"


def test_no_clear_requirement():
    assert classify_candidate(
        "The website is nice."
    ) == "Unclear"


def test_explicit_exclusion():
    assert classify_candidate(
        "Do not include payment integration."
    ) == "Confirmed"


def test_no_mobile_app():
    assert classify_candidate(
        "No mobile app is required."
    ) == "Confirmed"


def test_uncertain_exclusion():
    assert classify_candidate(
        "We may not need payment integration."
    ) == "Unclear"


def test_uncertain_positive_requirement():
    assert classify_candidate(
        "We might need user registration."
    ) == "Unclear"
def test_awesome_design_is_unclear():
    assert classify_candidate(
        "Make the website awesome."
    ) == "Unclear"


def test_world_class_design_is_unclear():
    assert classify_candidate(
        "The platform should look world-class."
    ) == "Unclear"


def test_premium_look_is_unclear():
    assert classify_candidate(
        "Give the application a premium feel."
    ) == "Unclear"


def test_stunning_interface_is_unclear():
    assert classify_candidate(
        "Create a stunning interface."
    ) == "Unclear"


def test_explicit_login_requirement_remains_confirmed():
    assert classify_candidate(
        "Implement user login using email and password."
    ) == "Confirmed"