import json
import re

def extract_json(text: str):
    """
    Robust JSON extractor for LLM outputs.
    - Handles markdown ```json blocks
    - Handles extra text before/after JSON
    - Extracts the FIRST valid JSON object
    Returns dict if found, else None
    """

    if not text or not isinstance(text, str):
        return None

    cleaned = text.strip()

    # --------------------------------------------------
    # 1️⃣ Remove markdown code fences if present
    # --------------------------------------------------
    # ```json { ... } ```  →  { ... }
    cleaned = re.sub(r"```json", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"```", "", cleaned)

    # --------------------------------------------------
    # 2️⃣ Try direct JSON parse
    # --------------------------------------------------
    try:
        return json.loads(cleaned)
    except Exception:
        pass

    # --------------------------------------------------
    # 3️⃣ Extract JSON object using balanced braces
    # --------------------------------------------------
    # This finds the first {...} block safely
    brace_stack = []
    start_index = None

    for i, char in enumerate(cleaned):
        if char == "{":
            if not brace_stack:
                start_index = i
            brace_stack.append(char)
        elif char == "}":
            if brace_stack:
                brace_stack.pop()
                if not brace_stack and start_index is not None:
                    json_str = cleaned[start_index : i + 1]
                    try:
                        return json.loads(json_str)
                    except Exception:
                        return None

    # --------------------------------------------------
    # 4️⃣ Regex fallback (last resort)
    # --------------------------------------------------
    try:
        match = re.search(r"\{[\s\S]*?\}", cleaned)
        if match:
            return json.loads(match.group())
    except Exception:
        pass

    return None
