from app.llm import get_llm
from app.graph.state import HealthState
from app.utils.json_parser import extract_json

llm = get_llm()

# ================================
# 1️⃣ Symptom Analysis
# ================================
def analyze_symptoms(state: HealthState) -> HealthState:
    prompt = f"""
SYSTEM RULES (MANDATORY):
- You are a medical health assistant.
- You MUST NOT diagnose diseases.
- You MUST NOT suggest treatments or medicines.
- You MUST NOT explain your answer.
- You MUST NOT include examples, code, markdown, or backticks.
- You MUST return ONLY valid JSON.
- Output must start with '{{' and end with '}}'.

TASK:
Summarize the patient's symptoms in simple language.

PATIENT DATA:
Age: {state['age']}
Gender: {state['gender']}
Symptoms: {', '.join(state['symptoms'])}
Duration: {state['duration_days']} days
Existing conditions: {', '.join(state['existing_conditions']) if state['existing_conditions'] else 'None'}

OUTPUT FORMAT (EXACT):
{{
  "symptom_summary": "simple explanation"
}}
"""

    response = llm.invoke(prompt)
    data = extract_json(response.content)

    state["symptom_analysis"] = (
        data["symptom_summary"] if data else "Unable to analyze symptoms."
    )
    return state


# ================================
# 2️⃣ Possible Conditions
# ================================
def suggest_conditions(state: HealthState) -> HealthState:
    prompt = f"""
SYSTEM RULES (MANDATORY):
- You MUST NOT explain anything.
- You MUST NOT suggest code, APIs, frameworks, or examples.
- You MUST NOT include markdown, text, or comments.
- You MUST return ONLY valid JSON.
- Output must start with '{{' and end with '}}'.

TASK:
List possible (NON-DIAGNOSTIC) health conditions related to the symptom summary.

SYMPTOM SUMMARY:
{state['symptom_analysis']}

OUTPUT FORMAT (EXACT):
{{
  "possible_conditions": [
    "Condition 1",
    "Condition 2",
    "Condition 3"
  ]
}}
"""

    response = llm.invoke(prompt)
    data = extract_json(response.content)

    state["possible_conditions"] = (
        data["possible_conditions"] if data else []
    )
    return state


# ================================
# 3️⃣ General Care Advice
# ================================
def general_care(state: HealthState) -> HealthState:
    prompt = f"""
SYSTEM RULES (MANDATORY):
- You MUST NOT prescribe medicine.
- You MUST NOT include explanations.
- You MUST NOT include code or markdown.
- You MUST return ONLY valid JSON.
- Output must start with '{{' and end with '}}'.

TASK:
Provide general self-care advice (lifestyle & monitoring only).

POSSIBLE CONDITIONS:
{state['possible_conditions']}

OUTPUT FORMAT (EXACT):
{{
  "general_advice": [
    "Advice 1",
    "Advice 2",
    "Advice 3"
  ]
}}
"""

    response = llm.invoke(prompt)
    data = extract_json(response.content)

    state["general_guidance"] = (
        data["general_advice"] if data else []
    )
    return state


# ================================
# 4️⃣ Final Safety Layer
# ================================
def safety_layer(state: HealthState) -> HealthState:
    state["final_response"] = {
        "symptom_summary": state["symptom_analysis"],
        "possible_conditions": state["possible_conditions"],
        "general_advice": state["general_guidance"],
        "disclaimer": (
            "This information is for educational purposes only. "
            "It is not a medical diagnosis. Please consult a licensed doctor."
        )
    }
    return state
