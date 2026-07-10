"""Shared JSON parsing utility used by all agents."""
import json
import re


def extract_json(raw: str, expect: str = "object"):
    """
    Robustly extract a JSON object or array from a model response.

    Handles:
    - Pure JSON responses
    - JSON wrapped in ```json ... ``` fences
    - JSON embedded inside prose text
    - Truncated JSON (attempts partial recovery)

    Args:
        raw: Raw string from the model
        expect: "object" (returns dict) or "array" (returns list)

    Returns:
        Parsed dict or list, or None if parsing fails completely.
    """
    if not raw:
        return None

    text = raw.strip()

    # 1. Strip markdown code fences
    if "```" in text:
        parts = text.split("```")
        # take the block after the first fence marker
        for part in parts[1:]:
            candidate = part.lstrip("json").lstrip("JSON").strip()
            if candidate:
                text = candidate
                break

    # 2. Try direct parse first (fastest path)
    try:
        result = json.loads(text)
        if expect == "array" and isinstance(result, list):
            return result
        if expect == "object" and isinstance(result, dict):
            return result
    except json.JSONDecodeError:
        pass

    # 3. Find outermost { } or [ ] bounds
    open_char  = "[" if expect == "array" else "{"
    close_char = "]" if expect == "array" else "}"
    start = text.find(open_char)
    end   = text.rfind(close_char)
    if start != -1 and end > start:
        candidate = text[start:end + 1]
        try:
            result = json.loads(candidate)
            if expect == "array" and isinstance(result, list):
                return result
            if expect == "object" and isinstance(result, dict):
                return result
        except json.JSONDecodeError:
            pass

    # 4. Last resort — try to find any JSON-like block with regex
    pattern = r'\[.*?\]' if expect == "array" else r'\{.*?\}'
    match = re.search(pattern, text, re.DOTALL)
    if match:
        try:
            result = json.loads(match.group())
            return result
        except json.JSONDecodeError:
            pass

    return None
