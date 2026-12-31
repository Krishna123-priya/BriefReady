
import re


PROJECT_TYPES = {
    "ecommerce": [
        r"\be-commerce\b",
        r"\becommerce\b",
        r"\bonline store\b",
        r"\bonline shop\b",
        r"\bshopping website\b",
        r"\bshop for\b",
        r"\bsell .* online\b",
        r"\bproducts online\b",
        r"\bbrowse products\b",
        r"\bpay at checkout\b",
        r"\bpay .* before .* download\b",
    ],

    "portfolio": [
        r"\bportfolio website\b",
        r"\bpersonal portfolio\b",
        r"\bdeveloper portfolio\b",
    ],

    "blog": [
        r"\bblog\b",
        r"\bblogging platform\b",
        r"\barticle publishing platform\b",
    ],

    "education": [
        r"\be-learning\b",
        r"\bonline learning\b",
        r"\blearning platform\b",
        r"\blms\b",
        r"\bonline course\b",
        r"\bschool portal\b",
        r"\bparent portal\b",
    ],

    "booking": [
        r"\bbooking platform\b",
        r"\breservation system\b",
        r"\bappointment booking\b",
        r"\bscheduling platform\b",
    ],

    "restaurant_website": [
        r"\brestaurant website\b",
        r"\bcafe website\b",
        r"\bwebsite for my cafe\b",
        r"\brestaurant menu\b",
        r"\bcafe menu\b",
        r"\bone-page site for my cafe\b",
    ],

    "mobile_application": [
        r"\bmobile app\b",
        r"\bmobile application\b",
        r"\bandroid app\b",
        r"\bios app\b",
        r"\bapp for\b",
        r"\btracking app\b",
        r"\bdelivery partner app\b",
        r"\bapplication similar to\b",
        r"\bapp similar to\b",
    ],

    "dashboard": [
        r"\bdashboard\b",
        r"\banalytics dashboard\b",
        r"\bHR dashboard\b",
    ],

    "saas_platform": [
        r"\bSaaS\b",
        r"\bsoftware as a service\b",
        r"\bsubscription platform\b",
        r"\bsubscription invoicing tool\b",
        r"\bCRM\b",
        r"\bplatform for clinics\b",
        r"\bclinic management platform\b",
    ],

    "event_website": [
        r"\bevent website\b",
        r"\bevent page\b",
        r"\bevent portal\b",
    ],

    "internal_tool": [
        r"\binternal tool\b",
        r"\binternal system\b",
        r"\binternal application\b",
        r"\boffice holidays\b",
        r"\bpolicy documents\b",
    ],

    "website_redesign": [
        r"\bwebsite redesign\b",
        r"\bredesign .* website\b",
        r"\bredesign our homepage\b",
        r"\bhomepage redesign\b",
    ],

    "ui_ux_design": [
        r"\bUI/UX\b",
        r"\bUI UX\b",
        r"\buser interface design\b",
        r"\binterface redesign\b",
        r"\bcheckout .* redesign\b",
        r"\bcheckout looks old\b",
    ],

    "web_application": [
        r"\bweb application\b",
        r"\bweb app\b",
    ],

    "business_website": [
        r"\bbusiness website\b",
        r"\bcompany website\b",
        r"\bcorporate website\b",
        r"\bwebsite for my business\b",
        r"\bwebsite for our business\b",
    ],

    "website": [
        r"\bwebsite\b",
        r"\bweb site\b",
    ],
}


def _is_negated_mention(text: str, match_start: int):
    """
    Ignore category mentions when the surrounding wording
    clearly indicates that the item is excluded or unchanged.
    """

    before = text[max(0, match_start - 60):match_start]

    negative_patterns = [
        r"\bleave\b",
        r"\bdon't change\b",
        r"\bdo not change\b",
        r"\bnot needed\b",
        r"\bnot required\b",
        r"\bnot included\b",
        r"\bdropped\b",
        r"\bno longer\b",
    ]

    return any(
        re.search(pattern, before, re.IGNORECASE)
        for pattern in negative_patterns
    )


def detect_project_type(request_text: str):
    text = request_text.lower()

    matches = []

    for project_type, patterns in PROJECT_TYPES.items():

        for pattern in patterns:

            match = re.search(pattern, text, re.IGNORECASE)

            if match and not _is_negated_mention(
                text,
                match.start()
            ):
                matches.append(project_type)
                break

    # A customer dashboard can be a feature of an
    # ecommerce project rather than a separate project.
    if "ecommerce" in matches and "dashboard" in matches:
        matches.remove("dashboard")

    # Remove generic website classification when a
    # more specific project category is detected.
    specific_matches = [
        item for item in matches
        if item != "website"
    ]

    if specific_matches:
        matches = specific_matches

    if len(matches) == 1:
        return matches[0]

    if len(matches) > 1:
        return "ambiguous"

    return "unknown"
