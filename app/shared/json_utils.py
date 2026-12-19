import re

_CODE_FENCE_PATTERN = re.compile(
    r"^\s*```(?:json)?\s*\n?(.*?)\n?\s*```\s*$",
    re.DOTALL | re.IGNORECASE,
)


def extract_json(raw: str) -> str:
    """Strip optional Markdown code fences from an LLM JSON response."""
    stripped = raw.strip()
    match = _CODE_FENCE_PATTERN.match(stripped)
    if match:
        return match.group(1).strip()
    return stripped
