# hides passwords and tokens in pasted text
import re

HIDDEN = "[HIDDEN]"


def hide_secrets(text):
    # Bearer abc123
    text = re.sub(r"(?i)bearer\s+\S+", f"Bearer {HIDDEN}", text)
    # password=abc123, token: abc123, api_key: "abc123"
    text = re.sub(
        r'(?i)(password|passwd|token|secret|api[_-]?key)("?\s*[=:]\s*)("[^"]*"|\S+)',
        rf"\1\2{HIDDEN}",
        text,
    )
    # https://user:abc123@example.com
    text = re.sub(r"://[^/\s:@]+:[^/\s@]+@", f"://{HIDDEN}@", text)
    return text