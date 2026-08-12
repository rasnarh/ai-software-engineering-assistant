import ToolButton from "./ToolButton";

function ToolPanel() {
  function handleToolClick(toolName) {
    console.log(`${toolName} clicked`);
  }

  return (
    <section>
      <h2>Available Tools</h2>

      <ToolButton
        title="AI Chat"
        onClick={() => handleToolClick("AI Chat")}
      />

      <ToolButton
        title="Explain Code"
        onClick={() => handleToolClick("Explain Code")}
      />

      <ToolButton
        title="Generate Documentation"
        onClick={() => handleToolClick("Generate Documentation")}
      />

      <ToolButton
        title="Debug Code"
        onClick={() => handleToolClick("Debug Code")}
      />
    </section>
  );
}

export default ToolPanel;