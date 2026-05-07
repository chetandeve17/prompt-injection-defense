from rules import SUSPICIOUS_PATTERNS

def sanitize_input(user_input):

    sanitized = user_input

    for pattern in SUSPICIOUS_PATTERNS:
        sanitized = sanitized.replace(pattern, "[FILTERED]")

    return sanitized