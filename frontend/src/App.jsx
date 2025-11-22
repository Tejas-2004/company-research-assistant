// frontend/src/App.jsx
import React, { useState, useEffect, useRef } from "react";

const BACKEND = import.meta.env.VITE_BACKEND_URL || "http://localhost:8000";

function ChatArea({ messages }) {
  return (
    <div className="chatBox">
      {messages.map((m, i) => (
        <div key={i} className={`msg ${m.role === "user" ? "user" : "agent"}`}>
          <div style={{ fontSize: 12, color: "#444", marginBottom: 6 }}>
            {m.role === "user" ? "You" : "Assistant"}
          </div>
          <div>{m.text}</div>
        </div>
      ))}
    </div>
  );
}

function PlanEditor({ plan, onRefresh, onClear }) {
  const [editing, setEditing] = useState(null);
  const [value, setValue] = useState("");

  useEffect(() => {
    if (editing && plan.sections && plan.sections[editing]) {
      setValue(plan.sections[editing].content || "");
    }
  }, [editing, plan]);

  async function save() {
    if (!editing) return;
    await fetch(`${BACKEND}/plan/edit`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ section: editing, content: value }),
    });
    setEditing(null);
    onRefresh();
  }

  return (
    <div>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 12 }}>
        <h2 style={{ margin: 0 }}>Account Plan</h2>
        <div style={{ display: "flex", gap: 8, alignItems: "center" }}>
          <div className="small">Company: <strong>{plan.company || "—"}</strong></div>
          {plan.company && (
            <button 
              onClick={onClear}
              style={{ 
                padding: "6px 12px", 
                borderRadius: 6, 
                backgroundColor: "#ff4444",
                color: "white",
                border: "none",
                cursor: "pointer",
                fontSize: "12px",
                fontWeight: "bold"
              }}
              title="Clear all chat messages and account plan"
            >
              Clear All
            </button>
          )}
        </div>
      </div>

      {!plan.sections && <div className="small">No plan yet — run a research job from the left.</div>}

      {plan.sections && Object.keys(plan.sections).length === 0 && <div className="small">Plan is empty. Run research.</div>}

      {plan.sections &&
        Object.keys(plan.sections).map((k) => (
          <div className="card" key={k}>
            <h3>{k}</h3>

            {editing === k ? (
              <div className="editArea">
                <textarea value={value} onChange={(e) => setValue(e.target.value)} />
                <div style={{ display: "flex", gap: 8 }}>
                  <button className="button" onClick={save}>Save</button>
                  <button onClick={() => setEditing(null)} style={{ padding: "10px 14px", borderRadius: 8 }}>Cancel</button>
                </div>
              </div>
            ) : (
              <>
                <p>{plan.sections[k]?.content || "— no content —"}</p>
                <div style={{ marginTop: 10 }}>
                  <button onClick={() => setEditing(k)} style={{ marginRight: 8 }}>Edit</button>
                </div>
              </>
            )}
          </div>
        ))}
    </div>
  );
}

export default function App() {
  const [query, setQuery] = useState("");
  const [messages, setMessages] = useState([]);
  const [plan, setPlan] = useState({});
  const controllerRef = useRef(null);

  useEffect(() => {
    fetchPlan();
  }, []);

  async function fetchPlan() {
    try {
      const r = await fetch(`${BACKEND}/plan`);
      if (!r.ok) {
        setPlan({ company: null, sections: {} });
        return;
      }
      const j = await r.json();

      // Normalize possible shapes
      let company = j.company || j.name || null;
      let rawSections = j.sections ?? j.plan ?? j?.sections ?? {};

      if (j.plan && j.plan.sections) rawSections = j.plan.sections;

      const normSections = {};
      for (const k of Object.keys(rawSections || {})) {
        const v = rawSections[k];
        if (v === null || v === undefined) {
          normSections[k] = { content: "" };
        } else if (Array.isArray(v)) {
          normSections[k] = { content: v.map(x => (typeof x === "string" ? x : JSON.stringify(x))).join("\n\n") };
        } else if (typeof v === "string") {
          normSections[k] = { content: v };
        } else if (typeof v === "object" && "content" in v) {
          normSections[k] = { content: v.content ?? "" };
        } else {
          normSections[k] = { content: JSON.stringify(v, null, 2) };
        }
      }

      // Ensure expected keys exist
      // REMOVED: No longer forcing default keys - now showing only sections with actual data
      // const defaultKeys = ["overview", "key_contacts", "pain_points", "tech_stack", "competitors"];
      // for (const dk of defaultKeys) if (!(dk in normSections)) normSections[dk] = { content: "" };

      setPlan({ company, sections: normSections, sources: j.sources ?? [] });
    } catch (e) {
      console.warn("Failed to fetch plan", e);
      setPlan({ company: null, sections: {} });
    }
  }

  function pushMessage(role, text) {
    setMessages((m) => [...m, { role, text }]);
  }

  function handleClear() {
    // Clear chat messages
    setMessages([]);
    localStorage.removeItem("chatMessages");
    
    // Clear account plan
    setPlan({ company: null, sections: {}, sources: [] });
  }

  // NEW: natural-language send -> backend will extract company via Gemini
  async function handleUserMessage(text) {
    if (!text || !text.trim()) return;
    pushMessage("user", text);
    
    // Clear previous plan when starting a new research query
    setPlan({ company: null, sections: {} });

    // abort previous if any
    if (controllerRef.current) {
      try { controllerRef.current.abort(); } catch (e) {}
    }
    controllerRef.current = new AbortController();

    try {
      const res = await fetch(`${BACKEND}/research`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text }),
        signal: controllerRef.current.signal,
      });

      if (!res.ok) {
        const body = await res.json().catch(()=>null);
        pushMessage("agent", `Error: ${res.status} ${body?.error || ''}`);
        return;
      }

      const reader = res.body.getReader();
      const decoder = new TextDecoder("utf-8");
      let buffer = "";

      while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        buffer += decoder.decode(value, { stream: true });

        const parts = buffer.split("\n\n");
        buffer = parts.pop();

        for (const part of parts) {
          if (!part.trim()) continue;
          const lines = part.split("\n");
          let event = "message", data = "";
          for (const line of lines) {
            if (line.startsWith("event:")) event = line.replace("event:", "").trim();
            if (line.startsWith("data:")) data += line.replace("data:", "").trim();
          }
          try {
            const obj = JSON.parse(data);
            if (event === "status") {
              pushMessage("agent", `[status] ${obj.status}${obj.count ? " — " + obj.count : ""}`);
            } else if (event === "conflict") {
              pushMessage("agent", `[conflict] ${obj.attribute}: ${JSON.stringify(obj.values)}`);
            } else if (event === "plan") {
              pushMessage("agent", "[plan generated]");
              fetchPlan();
            } else {
              pushMessage("agent", JSON.stringify(obj));
            }
          } catch (e) {
            pushMessage("agent", data);
          }
        }
      }
    } catch (err) {
      if (err.name === "AbortError") pushMessage("agent", "[stream aborted]");
      else pushMessage("agent", `Stream error: ${err.message}`);
    }
  }

  return (
    <div className="app">
      <div className="left">
        <div className="header">
          <div className="h1">Company Research Assistant</div>
          <div className="badge">Chat</div>
        </div>

        <ChatArea messages={messages} />

        <div className="inputRow" style={{ marginTop: 8 }}>
          <input
            className="input"
            placeholder="Ask naturally, e.g. 'Can you check Tesla's recent announcements?'"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={(e) => { if (e.key === "Enter") { handleUserMessage(query); setQuery(""); } }}
          />
          <button className="button" onClick={() => { handleUserMessage(query); setQuery(""); }}>Send</button>
        </div>

        <div className="footerNote">Tip: Ask naturally — the assistant will extract the company automatically.</div>
      </div>

      <div className="right">
        <PlanEditor plan={plan} onRefresh={fetchPlan} onClear={handleClear} />
      </div>
    </div>
  );
}
