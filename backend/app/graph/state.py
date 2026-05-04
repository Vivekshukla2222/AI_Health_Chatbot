from typing import List, TypedDict, Optional

class HealthState(TypedDict):
    age: int
    gender: str
    symptoms: List[str]
    duration_days: int
    existing_conditions: List[str]

    symptom_analysis: Optional[str]
    possible_conditions: Optional[str]
    general_guidance: Optional[str]
    final_response: Optional[str]
