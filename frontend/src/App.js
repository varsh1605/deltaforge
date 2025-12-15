import { useState } from "react";
import "./App.css";

function App() {
  const [resumeFile, setResumeFile] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [result, setResult] = useState("");

  // Chatbot
  const [chatInput, setChatInput] = useState("");
  const [chatHistory, setChatHistory] = useState([]);

  const analyze = async () => {
    if (!resumeFile || !jobDescription) {
      alert("Upload resume and enter job description");
      return;
    }

    const formData = new FormData();
    formData.append("resume", resumeFile);
    formData.append("job_description", jobDescription);

    try {
      const response = await fetch("http://127.0.0.1:8000/match", {
        method: "POST",
        body: formData,
      });
      const data = await response.json();
      setResult(
        `Match Score: ${data.match_score}%\n\n` +
        `Matched Skills: ${data.matched_skills.join(", ")}\n\n` +
        `Missing Skills: ${data.missing_skills.join(", ")}\n\n` +
        `Suggestions:\n- ${data.suggestions.join("\n- ")}`
      );
    } catch (error) {
      setResult("Error connecting to backend");
    }
  };

  const sendChat = async () => {
    if (!chatInput) return;

    const formData = new FormData();
    formData.append("message", chatInput);

    try {
      const response = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        body: formData,
      });
      const data = await response.json();
      setChatHistory([...chatHistory, { user: chatInput, bot: data.reply }]);
      setChatInput("");
    } catch (error) {
      setChatHistory([...chatHistory, { user: chatInput, bot: "Error connecting to backend" }]);
      setChatInput("");
    }
  };

  return (
    <div className="container">
      {/* HEADER */}
      <h1 className="main-title">Career Compass 🧭</h1>

      {/* CONTENT (TOP → BOTTOM) */}
      <div className="content">

        {/* Resume Analyzer */}
        <div className="card analyzer">
          <label>Upload Resume</label>
          <input type="file" onChange={(e) => setResumeFile(e.target.files[0])} />

          <label>Job Description</label>
          <textarea
            rows="6"
            value={jobDescription}
            onChange={(e) => setJobDescription(e.target.value)}
            placeholder="Paste job description here..."
          />

          <button onClick={analyze}>Analyze Match</button>

          {result && (
            <pre className="result-box">{result}</pre>
          )}
        </div>

        {/* Chatbot (BELOW analyzer) */}
        <div className="card chatbot">
          <h2>Ask Career Compass 🤖</h2>

          <div className="chat-box">
            {chatHistory.map((chat, index) => (
              <div key={index} className="chat-line">
                <b>You:</b> {chat.user}<br />
                <b>Bot:</b> {chat.bot}
                <hr />
              </div>
            ))}
          </div>

          <input
            type="text"
            value={chatInput}
            onChange={(e) => setChatInput(e.target.value)}
            placeholder="Ask me about resume, skills or match..."
          />
          <button onClick={sendChat}>Send</button>
        </div>

      </div>
    </div>
  );
}

export default App;