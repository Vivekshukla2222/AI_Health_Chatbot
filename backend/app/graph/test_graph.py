from app.graph.workflow import build_health_graph

app = build_health_graph()

input_data = {
    "age": 30,
    "gender": "female",
    "symptoms": ["headache", "nausea", "fatigue"],
    "duration_days": 2,
    "existing_conditions": [],
    "symptom_analysis": None,
    "possible_conditions": None,
    "general_guidance": None,
    "final_response": None
}

result = app.invoke(input_data)

print(result["final_response"])
