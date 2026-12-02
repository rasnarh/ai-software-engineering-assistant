import ToolButton from "./ToolButton";

function ToolPanel({ selectedTool, onSelectTool }) {

  return (
    <section>
      <h2>Available Tools</h2>

      <ToolButton
        title="AI Chat"
        active={selectedTool === "chat"}
        onClick={() => onSelectTool("chat")}
      />

      <ToolButton
        title="Explain Code"
        active={selectedTool === "explain-code"}
        onClick={() => onSelectTool("explain-code")}
      />

      <ToolButton
        title="Generate Documentation"
        active={selectedTool === "generate-documentation"}
        onClick={() => onSelectTool("generate-documentation")}
      />

      <ToolButton
        title="Debug Code"
        active={selectedTool === "debug"}
        onClick={() => onSelectTool("debug")}
      />
    </section>
  );
}

export default ToolPanel;
