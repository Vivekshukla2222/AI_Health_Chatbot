from pydantic import BaseModel, Field
from typing import List, Optional

class PatientInput(BaseModel):
    age: int = Field(..., gt=0, lt=120, example=35)
    gender: str = Field(..., example="male")
    symptoms: List[str] = Field(..., example=["fever", "cough"])
    duration_days: int = Field(..., ge=0, example=3)
    existing_conditions: Optional[List[str]] = Field(
        default=[],
        example=["diabetes"]
    )
