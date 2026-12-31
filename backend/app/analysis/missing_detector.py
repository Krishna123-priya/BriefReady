
import re


# --------------------------------------------------
# GENERAL CHECKS
# --------------------------------------------------

GENERAL_CHECKLIST = {
    "Budget": [
        "budget",
        "cost",
        "pricing",
        "price range",
        "estimated cost"
    ],

    "Delivery deadline": [
        "deadline",
        "delivery date",
        "launch date",
        "completion date",
        "deliver by",
        "complete by",
        "launch by",
        "finish by"
    ],

    "Design direction": [
        "design direction",
        "design style",
        "visual style",
        "design should be",
        "theme",
        "colour scheme",
        "color scheme",
        "minimalist design",
        "modern design"
    ],

    "Target platform": [
        "android",
        "ios",
        "web application",
        "web app",
        "website",
        "mobile app",
        "mobile application",
        "desktop application",
        "desktop app"
        "online learning platform",
    ],

    "Content ownership": [
        "content provided by",
        "content supplied by",
        "content will be provided by",
        "client will provide content",
        "we will provide content",
        "client provides",
        "we provide the content"
        "we will provide all course content",
        "all course content will be provided",
        "i will provide",
"i will supply",
    ]
}

ECOMMERCE_APPLICABILITY = {
    "Product catalogue": [
        "e-commerce",
        "ecommerce",
        "online store",
        "online shop",
        "sell products",
        "product listings",
        "browse products",
    ],

    "Shopping cart and checkout": [
        "shopping cart",
        "add to cart",
        "checkout",
        "place orders",
        "buy products",
    ],

    "Payment gateway / provider selection": [
        "e-commerce",
        "ecommerce",
        "online store",
        "online shop",
        "checkout",
        "online payments",
        "payment gateway",
        "payment integration",
    ],

    "Shipping and delivery": [
    "e-commerce",
    "ecommerce",
    "online store",
    "online shop",
    "physical products",
    "ship products",
    "shipping",
    "product delivery",
    "deliver products",
    "logistics"
],

    "Return and refund policy": [
        "physical products",
        "shipping",
        "ship products",
        "product delivery",
        "return policy",
        "refund policy",
        "returns",
        "refunds",
    ],

    "Admin dashboard": [
    "admin dashboard",
    "admin panel"
],

    "User authentication": [
        "customer accounts",
        "user accounts",
        "customer login",
        "user login",
        "user registration",
        "customer registration",
        "sign up",
        "login",
        "log in",
        "authentication",
    ],

    "Product data source": [
        "product database",
        "product data",
        "inventory data",
        "product information source",
        "manage inventory",
    ],

    "Third-party integrations": [
        "third-party integration",
        "third party integration",
        "external api",
        "integrate with",
        "integration with",
        "payment gateway",
    ],

   "Hosting and deployment": [
    "e-commerce",
    "ecommerce",
    "online store",
    "online shop",
    "hosting",
    "deployment",
    "deploy on",
    "server",
    "cloud hosting"
],

    "Maintenance and support": [
        "maintenance",
        "technical support",
        "post-launch support",
        "ongoing support",
    ],

    "Acceptance criteria": [
        "acceptance criteria",
        "definition of done",
        "success criteria",
        "completion criteria",
    ],
}
# --------------------------------------------------
# PROJECT-SPECIFIC CHECKLISTS
# --------------------------------------------------

CHECKLISTS = {

    "ecommerce": {
        "Product catalogue": [
            "product catalogue",
            "product catalog",
            "product listings",
            "browse products",
            "product categories"
        ],
        "Shopping cart and checkout": [
            "shopping cart",
            "add to cart",
            "checkout",
            "cart functionality"
        ],
        "Payment gateway / provider selection": [
            "payment gateway",
            "online payment",
            "payment methods",
            "payment"
        ],
        "Shipping and delivery": [
    "shipping",
    "delivery",
    "logistics"
],
        "Return and refund policy": [
            "return",
            "refund"
        ],
        "Admin dashboard": [
    "manage products",
    "manage orders",
    "manage inventory",
    "admin panel",
    "admin dashboard",
    "order management",
    "inventory management",
],
        "User authentication": [
            "login",
            "log in",
            "authentication",
            "register",
            "sign up"
        ],
        "Product data source": [
            "product database",
            "product data",
            "inventory data",
            "product information source"
        ],
        "Third-party integrations": [
            "third-party integration",
            "third party integration",
            "external api",
            "integration with",
            "integrate with"
        ],
        "Hosting and deployment": [
    "hosting",
    "deployment",
    "deploy on",
    "cloud hosting"
],
        "Maintenance and support": [
            "maintenance",
            "technical support",
            "post-launch support",
            "ongoing support"
        ],
        "Acceptance criteria": [
            "acceptance criteria",
            "definition of done",
            "success criteria",
            "completion criteria"
        ]
    },

    "portfolio": {
        "Projects section": [
            "projects section",
            "projects",
            "work samples",
            "portfolio projects"
        ],
        "About section": [
            "about section",
            "about me",
            "about page"
        ],
        "Contact section": [
            "contact section",
            "contact form",
            "contact page"
        ],
        "Resume or CV": [
            "resume",
            "cv"
        ],
        "Target audience": [
            "target audience",
            "recruiters",
            "potential employers",
            "clients"
        ],
        "Hosting and deployment": [
    "e-commerce",
    "ecommerce",
    "online store",
    "online shop",
    "hosting",
    "deployment",
    "deploy",
    "server",
    "cloud hosting",
],
        "Maintenance and support": [
            "maintenance",
            "post-launch support",
            "ongoing support"
        ],
        "Acceptance criteria": [
            "acceptance criteria",
            "definition of done",
            "success criteria"
        ]
    },

    "blog": {
        "Article management": [
            "article management",
            "create articles",
            "publish articles",
            "manage articles"
        ],
        "Categories and tags": [
            "categories",
            "tags"
        ],
        "Admin dashboard": [
            "admin dashboard",
            "admin panel"
        ],
        "Comments": [
            "comments",
            "comment section"
        ],
        "Content source": [
            "content provided by",
            "content supplied by",
            "authors will write",
            "writers will provide",
            "client will provide content"
        ],
        "Hosting and deployment": [
            "hosting",
            "deployment",
            "deploy on",
            "cloud hosting"
        ],
        "Maintenance and support": [
            "maintenance",
            "post-launch support",
            "ongoing support"
        ],
        "Acceptance criteria": [
            "acceptance criteria",
            "definition of done",
            "success criteria"
        ]
    },

    "education": {
        "Course management": [
            "course management",
            "create courses",
            "manage courses",
            "upload courses",
            "manage their content",
            "manage course content"
        ],
        "Student authentication": [
            "student login",
            "student registration",
            "student authentication",
            "students to register",
            "register",
            "log in"
        ],
        "Progress tracking": [
            "progress tracking",
            "track progress",
            "track their learning progress",
            "learning progress"
        ],
        "Assessments": [
            "assessments",
            "quizzes",
            "exams",
            "assignments"
        ],
        "Payment methods": [
            "payment methods",
            "payment gateway",
            "online payment"
        ],
        "Subscription plans": [
            "subscription plans",
            "monthly subscription",
            "yearly subscription"
        ],
        "Live classes": [
            "live classes",
            "live class",
            "live sessions",
            "virtual classes"
        ],
        "Target users": [
            "students",
            "teachers",
            "parents",
            "educators",
            "learners"
        ],
        "Hosting and deployment": [
            "hosting",
            "deployment",
            "deploy on",
            "cloud hosting"
        ],
        "Maintenance and support": [
            "maintenance",
            "post-launch support",
            "ongoing support"
        ],
        "Acceptance criteria": [
            "acceptance criteria",
            "definition of done",
            "success criteria"
        ]
    },

    "booking": {
        "Appointment scheduling": [
            "appointment scheduling",
            "schedule appointments",
            "booking calendar"
        ],
        "Availability management": [
            "availability",
            "available slots"
        ],
        "Booking confirmation": [
            "booking confirmation",
            "reservation confirmation"
        ],
        "Cancellation policy": [
            "cancellation policy",
            "cancel bookings"
        ],
        "Target users": [
            "customers",
            "clients",
            "patients",
            "service providers"
        ],
        "Notifications": [
            "notifications",
            "email reminders",
            "sms reminders",
            "booking reminders"
        ],
        "Third-party integrations": [
            "third-party integration",
            "external api",
            "integrate with",
            "integration with"
        ],
        "Hosting and deployment": [
            "hosting",
            "deployment",
            "deploy on",
            "cloud hosting"
        ],
        "Maintenance and support": [
            "maintenance",
            "post-launch support",
            "ongoing support"
        ],
        "Acceptance criteria": [
            "acceptance criteria",
            "definition of done",
            "success criteria"
        ]
    }
}


# --------------------------------------------------
# UNCERTAINTY AND EXCLUSION DETECTION
# --------------------------------------------------

UNDECIDED_PATTERNS = [
    r"\bhaven't decided\b",
    r"\bhasn't decided\b",
    r"\bhave not decided\b",
    r"\bnot yet decided\b",
    r"\bnot decided\b",
    r"\bto be decided\b",
    r"\bnot sure\b",
    r"\bundecided\b",
    r"\bwe need to decide\b",
    r"\bdecision pending\b",
    r"\bnot finalized\b",
    r"\bnot finalised\b",
    r"\bstill considering\b"
]


NEGATIVE_BEFORE_PATTERNS = [
    r"\bdo not include\b",
    r"\bdon't include\b",
    r"\bdoes not include\b",
    r"\bdoesn't include\b",
    r"\bwithout\b",
    r"\bexclude\b",
    r"\bavoid\b",
    r"\bno\b",
    r"\bmust not\b",
    r"\bshould not\b",
    r"\bshouldn't\b",
    r"\bmustn't\b",
    r"\bdon't require\b",
    r"\bnot require\b",
    r"\bnot needed\b",
    r"\bnot required\b",
    r"\bnot want\b",
    r"\bdo not want\b",
    r"\bdon't want\b"
]


NEGATIVE_AFTER_PATTERNS = [
    r"^\s*(?:is|are|was|were)\s+not\s+required\b",
    r"^\s*(?:is|are|was|were)\s+not\s+needed\b",
    r"^\s+not\s+required\b",
    r"^\s+not\s+needed\b",
    r"^\s+is\s+excluded\b"
]


# --------------------------------------------------
# MATCHING HELPERS
# --------------------------------------------------

def keyword_pattern(keyword: str):
    """
    Convert a checklist keyword into a case-insensitive
    regular expression with basic plural support.
    """

    plural_keywords = {
        "refund": r"refunds?",
        "return": r"returns?",
        "live class": r"live classes?",
        "assessment": r"assessments?",
        "quiz": r"quizzes",
        "exam": r"exams?",
        "assignment": r"assignments?",
        "category": r"categories",
        "tag": r"tags?",
        "notification": r"notifications?",
        "integration": r"integrations?"
    }

    pattern = plural_keywords.get(
        keyword.lower(),
        re.escape(keyword)
    )

    return re.compile(
        r"(?<!\w)" + pattern + r"(?!\w)",
        re.IGNORECASE
    )


def split_sentences(text: str):
    return re.split(r"(?<=[.!?])\s+", text)


def is_undecided_mention(text: str, keyword: str):
    """
    Detect a keyword appearing in a sentence where
    the client explicitly says the decision is pending.
    """

    pattern = keyword_pattern(keyword)

    for sentence in split_sentences(text):

        if not pattern.search(sentence):
            continue

        if any(
            re.search(cue, sentence, re.IGNORECASE)
            for cue in UNDECIDED_PATTERNS
        ):
            return True

    return False


def is_positive_mention(text: str, keyword: str):
    """
    Detect a positive mention while ignoring explicit
    exclusions and undecided statements.
    """

    pattern = keyword_pattern(keyword)

    for sentence in split_sentences(text):

        if not pattern.search(sentence):
            continue

        if any(
            re.search(cue, sentence, re.IGNORECASE)
            for cue in UNDECIDED_PATTERNS
        ):
            continue

        for match in pattern.finditer(sentence):

            before = sentence[
                max(0, match.start() - 60):match.start()
            ]

            after = sentence[
                match.end():match.end() + 45
            ]

            negative_before = any(
                re.search(p, before, re.IGNORECASE)
                for p in NEGATIVE_BEFORE_PATTERNS
            )

            negative_after = any(
                re.search(p, after, re.IGNORECASE)
                for p in NEGATIVE_AFTER_PATTERNS
            )

            if negative_before or negative_after:
                continue

            return True

    return False


def is_checklist_item_found(text: str, keywords: list):
    """
    A checklist item is considered specified when
    at least one of its keywords has a positive mention.
    """

    return any(
        is_positive_mention(text, keyword)
        for keyword in keywords
    )

def is_ecommerce_decision_applicable(
    request_text: str,
    requirement: str
):
    keywords = ECOMMERCE_APPLICABILITY.get(
        requirement,
        []
    )

    return is_checklist_item_found(
        request_text,
        keywords
    )

# --------------------------------------------------
# MISSING REQUIREMENT DETECTION
# --------------------------------------------------

def detect_general_missing_requirements(request_text: str):

    missing_requirements = []

    for requirement, keywords in GENERAL_CHECKLIST.items():

        found = is_checklist_item_found(
            request_text,
            keywords
        )

        if not found:
            missing_requirements.append({
                "requirement": requirement,
                "status": "Missing",
                "reason": (
                    f"The client has not specified "
                    f"{requirement.lower()}."
                )
            })

    return missing_requirements


def detect_missing_requirements(
    request_text: str,
    project_type: str
):
    """
    Detect missing decisions using:
    1. Project-specific checklist
    2. General project decisions

    Unknown project types are not assigned checklist
    questions because their relevance cannot be established.
    """

    if not request_text.strip():
        return []

    if project_type == "unknown":
        return []

    missing_requirements = []

    checklist = CHECKLISTS.get(project_type, {})

    # Project-specific decisions.
    for requirement, keywords in checklist.items():

        # Apply conditional relevance rules to ecommerce.
        if project_type == "ecommerce":

            applicable = is_ecommerce_decision_applicable(
                request_text,
                requirement
            )

            if not applicable:
                continue

        found = is_checklist_item_found(
            request_text,
            keywords
        )

        if not found:
            missing_requirements.append({
                "requirement": requirement,
                "status": "Missing",
                "reason": (
                    f"The client has not specified "
                    f"{requirement.lower()}."
                )
            })

    # General decisions.
    missing_requirements.extend(
        detect_general_missing_requirements(request_text)
    )

    return missing_requirements