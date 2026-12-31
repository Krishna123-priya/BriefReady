
from backend.app.analysis.project_detector import detect_project_type


def test_detect_ecommerce():
    assert detect_project_type(
        "Build an e-commerce website."
    ) == "ecommerce"


def test_detect_portfolio():
    assert detect_project_type(
        "Create a developer portfolio website."
    ) == "portfolio"


def test_detect_blog():
    assert detect_project_type(
        "Build a blogging platform."
    ) == "blog"


def test_detect_education():
    assert detect_project_type(
        "Create an online learning platform."
    ) == "education"


def test_detect_booking():
    assert detect_project_type(
        "Build an appointment booking platform."
    ) == "booking"


def test_unknown_project():
    assert detect_project_type(
        "Build something useful."
    ) == "unknown"


def test_ambiguous_project():
    assert detect_project_type(
        "Build an e-commerce website and a blog."
    ) == "ambiguous"
