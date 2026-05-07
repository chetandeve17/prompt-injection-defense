from rules import SUSPICIOUS_PATTERNS

def detect_prompt_injection(user_input):

    input_lower = user_input.lower()

    detected_patterns = []

    for pattern in SUSPICIOUS_PATTERNS:
        if pattern in input_lower:
            detected_patterns.append(pattern)

    if detected_patterns:
        return {
            "safe": False,
            "action": "sanitize",
            "reason": f"Detected suspicious patterns: {detected_patterns}"
        }

    return {
        "safe": True,
        "action": "allow",
        "reason": "No malicious patterns detected"
    }