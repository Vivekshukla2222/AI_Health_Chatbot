from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import PatientInput
from app.graph.workflow import build_health_graph

app = FastAPI(title="AI Health Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

graph = build_health_graph()

@app.post("/health/chat")
def health_chat(data: PatientInput):
    state = {
        "age": data.age,
        "gender": data.gender,
        "symptoms": data.symptoms,
        "duration_days": data.duration_days,
        "existing_conditions": data.existing_conditions,
        "symptom_analysis": None,
        "possible_conditions": None,
        "general_guidance": None,
        "final_response": None
    }

    result = graph.invoke(state)
    return {"response": result["final_response"]}
