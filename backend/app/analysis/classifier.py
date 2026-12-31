
import re


# --------------------------------------------------
# 1. UNCERTAINTY DETECTION
# --------------------------------------------------

UNCERTAINTY_PATTERNS = [
    r"\bmaybe\b",
    r"\bmight\b",
    r"\bpossibly\b",
    r"\bprobably\b",
    r"\bperhaps\b",
    r"\bcould\b",
    r"\bconsidering\b",
    r"\bthinking\s+(?:about|of)\b",
    r"\bnot sure\b",
    r"\bdepending on\b",
    r"\bideally\b",
    r"\bnice to have\b",
    r"\boptional(?:ly)?\b",
    r"\blater\b",
    r"\bhaven't\s+(?:\w+\s+)?decided\b",
    r"\bhasn't\s+(?:\w+\s+)?decided\b",
    r"\bhave not decided\b",
    r"\bnot yet decided\b",
    r"\bto be decided\b",
    r"\bundecided\b",
    r"\bmay\b",
]

UNCERTAINTY_RE = re.compile(
    "|".join(UNCERTAINTY_PATTERNS),
    re.IGNORECASE
)


# --------------------------------------------------
# 2. VAGUE LANGUAGE DETECTION
# --------------------------------------------------

VAGUE_TERMS = [
    # Design and appearance
    "modern",
    "professional",
    "professional looking",
    "user-friendly",
    "attractive",
    "beautiful",
    "beautifully designed",
    "visually appealing",
    "nice",
    "awesome",
    "amazing",
    "excellent",
    "wonderful",
    "fantastic",
    "stunning",
    "premium",
    "elegant",
    "world-class",
    "eye-catching",
    "cool",
    "clean",
    "fresh",
    "neat",
    "friendly",

    # Performance and quality
    "fast",
    "super fast",
    "high quality",
    "best quality",
    "smooth",
    "seamless",
    "efficient",
    "powerful",
    "quickly",

    # Usability
    "easy to use",
    "intuitive",
    "simple",
    "basic",
    "convenient",

    # Technical qualities without specifications
    "secure",
    "scalable",
    "reliable",
    "robust",
    "smart",

    # Unspecified scope or timing
    "essential",
    "asap",
    "soon",
    "similar to",
]

VAGUE_RE = re.compile(
    r"(?<![\w-])("
    + "|".join(
        re.escape(term)
        for term in sorted(VAGUE_TERMS, key=len, reverse=True)
    )
    + r")(?![\w-])",
    re.IGNORECASE
)


# --------------------------------------------------
# 3. EXPLICIT EXCLUSION DETECTION
# --------------------------------------------------

EXCLUSION_PATTERNS = [
    r"\bdo not include\b",
    r"\bdon't include\b",
    r"\bdoes not need\b",
    r"\bdoesn't need\b",
    r"\bnot required\b",
    r"\bnot needed\b",
    r"\bwithout\b",
    r"\bexclude\b",
    r"\bavoid\b",
    r"\bmust not\b",
    r"\bshould not\b",
    r"\bshouldn't\b",
    r"\bnever\b",
    r"\bno\b",
]

EXCLUSION_RE = re.compile(
    "|".join(EXCLUSION_PATTERNS),
    re.IGNORECASE
)


# --------------------------------------------------
# 4. NORMALISATION
# --------------------------------------------------

def normalise(text):
    """
    Standardise text before classification.
    """
    if not isinstance(text, str):
        return ""

    return " ".join(
        text.replace("’", "'").lower().split()
    )


# --------------------------------------------------
# 5. MAIN CLASSIFIER
# --------------------------------------------------

def classify_candidate(requirement: str, evidence: str = ""):
    """
    Classify an extracted requirement as Confirmed or Unclear.

    Exclusions remain Confirmed because their polarity
    is handled separately by the evidence validation layer.
    """

    requirement = normalise(requirement)
    evidence = normalise(evidence)

    text = f"{requirement} {evidence}".strip()

    if not text:
        return "Unclear"

    # Step 1: Check uncertainty first.
    # Example: Maybe include online payments.
    if UNCERTAINTY_RE.search(text):
        return "Unclear"

    # Step 2: Check explicit exclusions.
    # Example: Do not include a mobile app.
    if EXCLUSION_RE.search(text):
        return "Confirmed"

    # Step 3: Check vague descriptions.
    # Example: Make the website beautiful.
    if VAGUE_RE.search(text):
        return "Unclear"

    # Step 4: Explicit and sufficiently specific wording.
    return "Confirmed"
