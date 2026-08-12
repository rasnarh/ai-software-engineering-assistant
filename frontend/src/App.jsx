import Header from "./components/Header";

function App() {
  return (
    <main>
      <Header />

      <section>
        <h2>Available Tools</h2>

        <button>AI Chat</button>
        <button>Explain Code</button>
        <button>Generate Documentation</button>
        <button>Debug Code</button>
      </section>
    </main>
  );
}

export default App;