
QUESTION_TEMPLATES = {
    "ecommerce": {
        "Payment gateway / provider selection": {
            "question": "Which payment gateway or payment methods would you prefer for the website?",
            "priority": "High"
        },
        "Shipping and delivery": {
            "question": "What shipping methods and delivery locations should be supported?",
            "priority": "High"
        },
        "Return and refund policy": {
            "question": "What return and refund policy should the platform follow?",
            "priority": "Medium"
        },
        "Admin dashboard": {
            "question": "Do you require an admin dashboard to manage products and orders?",
            "priority": "Medium"
        },
        "User authentication": {
            "question": "Should users be able to register and log in?",
            "priority": "High"
        }
    },

    "portfolio": {
        "Projects section": {
            "question": "Which projects should be showcased in the portfolio?",
            "priority": "Medium"
        },
        "About section": {
            "question": "What information should the About section contain?",
            "priority": "Medium"
        },
        "Contact section": {
            "question": "How should visitors contact you?",
            "priority": "High"
        },
        "Resume or CV": {
            "question": "Would you like to include a downloadable resume or CV?",
            "priority": "Low"
        }
    },

    "blog": {
        "Article management": {
            "question": "Who should be able to create and publish articles?",
            "priority": "High"
        },
        "Categories and tags": {
            "question": "Should articles be organised using categories and tags?",
            "priority": "Medium"
        },
        "Admin dashboard": {
            "question": "Do you need an admin dashboard to manage blog content?",
            "priority": "Medium"
        },
        "Comments": {
            "question": "Should readers be allowed to comment on articles?",
            "priority": "Low"
        }
    },

    "education": {
        "Course management": {
            "question": "Who will create and manage the courses?",
            "priority": "High"
        },
        "Student authentication": {
            "question": "How should students register and log in?",
            "priority": "High"
        },
        "Progress tracking": {
            "question": "How should student learning progress be measured and displayed?",
            "priority": "Medium"
        },
        "Assessments": {
            "question": "What types of quizzes, assignments or exams should be supported?",
            "priority": "Medium"
        },
        "Payment methods": {
            "question": "Which payment methods should students be able to use?",
            "priority": "High"
        },
        "Subscription plans": {
            "question": "Should the platform offer monthly, yearly or one-time payment plans?",
            "priority": "High"
        },
        "Live classes": {
            "question": "Should live classes be included in the first version?",
            "priority": "Medium"
        }
    },

    "booking": {
        "Appointment scheduling": {
            "question": "How should customers select and schedule appointments?",
            "priority": "High"
        },
        "Availability management": {
            "question": "Who will manage available booking slots?",
            "priority": "High"
        },
        "Booking confirmation": {
            "question": "How should customers receive booking confirmations?",
            "priority": "Medium"
        },
        "Cancellation policy": {
            "question": "What cancellation and rescheduling policy should apply?",
            "priority": "Medium"
        }
    }
}


def generate_clarification_questions(
    missing_requirements: list,
    project_type: str
):
    questions = []
    templates = QUESTION_TEMPLATES.get(project_type, {})

    for missing_item in missing_requirements:
        requirement_name = missing_item["requirement"]
        template = templates.get(requirement_name)

        if template:
            questions.append({
                "question": template["question"],
                "priority": template["priority"],
                "reason": (
                    f"Clarification needed for "
                    f"{requirement_name.lower()}."
                )
            })

    return questions
