import { useState } from "react";

const API = import.meta.env.VITE_API_URL || "http://localhost:8000";

export default function App() {
  const [txt, setTxt] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function enviar() {
    setLoading(true);
    setError("");
    setAnswer("");
    try {
      const res = await fetch(`${API}/ask`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ txt }),
      });
      if (!res.ok) throw new Error("Falha na requisição");
      const data = await res.json();
      setAnswer(data.answer);
    } catch (e) {
      setError("Algo deu errado. Tente de novo.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main style={{ maxWidth: 600, margin: "40px auto", fontFamily: "sans-serif" }}>
      <h1>Olá, LLM!</h1>
      <textarea
        rows={4}
        style={{ width: "100%" }}
        value={txt}
        onChange={(e) => setTxt(e.target.value)}
        placeholder="Pergunte alguma coisa..."
      />
      <button onClick={enviar} disabled={loading || !txt.trim()}>
        {loading ? "Pensando..." : "Enviar"}
      </button>
      {error && <p style={{ color: "crimson" }}>{error}</p>}
      {answer && <p>{answer}</p>}
    </main>
  );
}
