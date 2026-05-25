# compliance_checker.py
# Scans text for phrases that could create legal or regulatory risk for EFGH.
# EFGH publishes for regulated financial institutions and government decision-makers,
# so content must never imply guaranteed financial outcomes.

RISKY_PHRASES = [
    "guaranteed revenue",
    "guaranteed roi",
    "guarantee roi",
    "guaranteed return",
    "guarantee return",
    "increase your revenue",
    "will increase revenue",
    "risk-free",
    "risk free",
    "profit guarantee",
    "passive income",
    "high yield",
    "investment return",
    "financial guarantee",
    "guaranteed growth",
    "guaranteed profit",
    "guaranteed adoption",
    "guaranteed monetisation",
    "guaranteed monetization",
    "guaranteed business growth",
    "double your revenue",
    "triple your revenue",
    "100% roi",
    "no risk",
]

# Safe alternatives to suggest when a risky phrase is detected
SAFE_ALTERNATIVES = {
    "guaranteed revenue": "enables revenue exploration",
    "guaranteed roi": "designed to support returns",
    "guarantee return": "may help support returns",
    "increase your revenue": "can support revenue growth",
    "will increase revenue": "is designed to support revenue",
    "risk-free": "low-friction",
    "passive income": "recurring revenue potential",
    "high yield": "strong performance potential",
    "investment return": "financial performance",
    "financial guarantee": "financial infrastructure support",
    "guaranteed growth": "designed to support growth",
    "guaranteed adoption": "designed to support adoption",
    "guaranteed monetisation": "helps platforms explore monetisation",
    "guaranteed business growth": "designed to support business growth",
}


def check_compliance(text: str) -> list:
    """
    Scan a block of text for risky phrases.

    Returns a list of dicts, each with:
      - phrase: the risky phrase found
      - suggestion: a safer alternative (if available)
    """
    text_lower = text.lower()
    findings = []

    for phrase in RISKY_PHRASES:
        if phrase in text_lower:
            findings.append(
                {
                    "phrase": phrase,
                    "suggestion": SAFE_ALTERNATIVES.get(
                        phrase, "Use safer wording — see README compliance notes"
                    ),
                }
            )

    return findings


def format_compliance_block(text: str) -> str:
    """
    Return a formatted compliance note string for embedding in content briefs.
    Returns an empty string if no issues are found.
    """
    findings = check_compliance(text)
    if not findings:
        return "_No compliance issues detected._"

    lines = ["**COMPLIANCE FLAGS — review before publishing:**", ""]
    for f in findings:
        lines.append(f"- Risky phrase: `{f['phrase']}`")
        lines.append(f"  Suggestion: {f['suggestion']}")
    return "\n".join(lines)
