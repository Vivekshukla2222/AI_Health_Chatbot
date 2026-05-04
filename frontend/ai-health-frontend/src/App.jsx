import "./index.css";
import HealthForm from "./components/HealthForm";

function App() {
  return (
    <div className="app">
      <header className="header">
        <h1>AI Health Assistant</h1>
        <p>General health guidance based on symptoms</p>
      </header>

      <main className="main">
        <HealthForm />
      </main>
    </div>
  );
}
export default App;
