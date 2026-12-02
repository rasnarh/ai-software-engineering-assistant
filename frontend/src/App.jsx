import { useState } from "react";
import ReactMarkdown from "react-markdown";
import Header from "./components/Header";
import ToolPanel from "./components/ToolPanel";
import "./App.css";

function App() {
  // Demo authentication state.
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [loginName, setLoginName] = useState("");
  const [username, setUsername] = useState("");
  const [loginError, setLoginError] = useState("");

  // Assistant form and response state.
  const [tool, setTool] = useState("chat");
  const [prompt, setPrompt] = useState("");
  const [code, setCode] = useState("");
  const [language, setLanguage] = useState("Python");
  const [response, setResponse] = useState("");
  const [responseMode, setResponseMode] = useState("demo");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // Demo login for the capstone presentation.
  // It accepts any non-empty username and does not store passwords.
  function handleLogin(event) {
    event.preventDefault();

    if (!loginName.trim()) {
      setLoginError("Enter a username to continue.");
      return;
    }

    setUsername(loginName.trim());
    setIsAuthenticated(true);
    setLoginError("");
  }

  // Ends the current demo session.
  function handleLogout() {
    setIsAuthenticated(false);
    setUsername("");
    setLoginName("");
  }

  async function runTool() {
    // Prevent empty requests from reaching the backend or LLM.
    if (!prompt.trim()) {
      setError("Describe your question, task, or issue first.");
      return;
    }

    setLoading(true);
    setError("");
    setResponse("");
    setResponseMode("demo");

    try {
      // Send the selected tool and user input to FastAPI.
      const result = await fetch(`/api/${tool}`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          prompt,
          code,
          language,
        }),
      });

      if (!result.ok) {
        // Read detailed validation information returned by FastAPI.
        const errorData = await result.json().catch(() => null);

        const detail =
          errorData?.detail?.[0]?.msg ||
          errorData?.detail ||
          "The assistant could not process this request.";

        throw new Error(detail);
      }

      const data = await result.json();

      // Display the generated response and identify AI or Demo mode.
      setResponse(data.response);
      setResponseMode(data.mode);
    } catch (requestError) {
      // Give users a clearer message when the backend cannot be reached.
      const message =
        requestError.message === "Failed to fetch"
          ? "The backend is not reachable. Make sure FastAPI is running on port 8000."
          : requestError.message;

      setError(message);
    } finally {
      setLoading(false);
    }
  }

  // Display the login screen before showing the assistant.
  if (!isAuthenticated) {
    return (
      <main className="login-page">
        <section className="login-card">
          <h1>AI Software Engineering Assistant</h1>
          <h2>Sign in</h2>

          <form onSubmit={handleLogin}>
            <label htmlFor="loginName">Username</label>

            <input
              id="loginName"
              value={loginName}
              onChange={(event) => setLoginName(event.target.value)}
              placeholder="Enter your username"
            />

            <button type="submit" className="run-button">
              Continue
            </button>
          </form>

          {loginError && <p className="error">{loginError}</p>}
        </section>
      </main>
    );
  }

  return (
    <main>
      <Header />

      <div className="account-bar">
        <span>Signed in as: {username}</span>
        <button onClick={handleLogout}>Log out</button>
      </div>

      <ToolPanel selectedTool={tool} onSelectTool={setTool} />

      <section className="workspace">
        <div className="field-group">
          <label htmlFor="prompt">What do you need help with?</label>

          <textarea
            id="prompt"
            value={prompt}
            onChange={(event) => setPrompt(event.target.value)}
            placeholder="Example: Explain how this function handles invalid input."
            rows="4"
          />
        </div>

        <div className="controls">
          <label htmlFor="language">Language</label>

          <select
            id="language"
            value={language}
            onChange={(event) => setLanguage(event.target.value)}
          >
            <option>Python</option>
            <option>JavaScript</option>
            <option>Java</option>
            <option>TypeScript</option>
          </select>

          <button
            className="run-button"
            onClick={runTool}
            disabled={loading}
          >
            {loading ? "Working..." : "Run assistant"}
          </button>
        </div>

        <div className="field-group">
          <label htmlFor="code">Code sample (optional)</label>

          <textarea
            id="code"
            className="code-input"
            value={code}
            onChange={(event) => setCode(event.target.value)}
            placeholder="Paste a code sample here for explanation, documentation, or debugging."
            rows="8"
          />
        </div>

        {error && <p className="error">{error}</p>}

        {response && (
          <article className="response-card">
            <div className="response-heading">
              <h2>Assistant response</h2>

              <span className={`mode-badge ${responseMode}`}>
                {responseMode === "ai" ? "AI mode" : "Demo mode"}
              </span>
            </div>

            <div className="response-content">
              <ReactMarkdown>{response}</ReactMarkdown>
            </div>
          </article>
        )}
      </section>
    </main>
  );
}

export default App;