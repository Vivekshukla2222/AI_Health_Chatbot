import { useState } from "react";

const API_URL = "http://127.0.0.1:8000/health/chat";

function HealthForm() {
  const [age, setAge] = useState("");
  const [gender, setGender] = useState("male");
  const [symptoms, setSymptoms] = useState("");
  const [duration, setDuration] = useState("");
  const [conditions, setConditions] = useState("");

  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const isEmergency =
    response &&
    response.symptom_summary.toLowerCase().includes("chest") ||
    response?.symptom_summary.toLowerCase().includes("breath");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError("");
    setResponse(null);

    const payload = {
      age: Number(age),
      gender,
      symptoms: symptoms.split(",").map((s) => s.trim()),
      duration_days: Number(duration),
      existing_conditions: conditions
        ? conditions.split(",").map((c) => c.trim())
        : [],
    };

    try {
      const res = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      const data = await res.json();
      console.log(data);
      setResponse(data.response);
    } catch {
      setError("Server not responding");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <form className="health-form" onSubmit={handleSubmit}>
        <h2>Patient Information</h2>

        <input placeholder="Age" type="number" value={age}
          onChange={(e) => setAge(e.target.value)} required />

        <select value={gender} onChange={(e) => setGender(e.target.value)}>
          <option value="male">Male</option>
          <option value="female">Female</option>
        </select>

        <input placeholder="Symptoms (comma separated)"
          value={symptoms} onChange={(e) => setSymptoms(e.target.value)} required />

        <input placeholder="Duration (days)"
          type="number" value={duration}
          onChange={(e) => setDuration(e.target.value)} required />

        <input placeholder="Existing conditions"
          value={conditions} onChange={(e) => setConditions(e.target.value)} />

        <button type="submit">
          {loading ? "Analyzing..." : "Get Health Advice"}
        </button>
      </form>

      {error && <p style={{ color: "red" }}>{error}</p>}

      {isEmergency && (
        <div className="emergency-box">
          ⚠️ Emergency Alert: Seek immediate medical attention.
        </div>
      )}

      {/* {response && (
        <div className="chat-box">
          <h3>🤖 AI Health Assistant</h3>

          <h4>🔍 Symptom Summary</h4>
          <p>{response.symptom_summary}</p>

          <h4>⚕️ Possible Conditions</h4>
          <p>{response.possible_conditions}</p>

          <h4>💡 General Care Advice</h4>
          <p>{response.general_advice}</p>

          <p className="disclaimer">⚠️ {response.disclaimer}</p>
        </div>
      )} */}
{response && (
  <div className="chat-box">
    <h3>🤖 AI Health Assistant</h3>

    <h4>🔍 Symptom Summary</h4>
    <p>{response.symptom_summary}</p>

    <h4>💲 Possible Conditions</h4>
    <ul>
      {Array.isArray(response.possible_conditions) &&
        response.possible_conditions.map((item, index) => (
          <li key={index}>{item}</li>
        ))}
    </ul>

    <h4>💡 General Care Advice</h4>
    <ul>
      {Array.isArray(response.general_advice) &&
        response.general_advice.map((item, index) => (
          <li key={index}>{item}</li>
        ))}
    </ul>

    <p className="disclaimer">
      ⚠️ {response.disclaimer}
    </p>
  </div>
)}

      
    </div>
  );
}

export default HealthForm;
