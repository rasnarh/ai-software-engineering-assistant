import ToolButton from "./ToolButton";

function ToolPanel() {
  return (
    <section>
      <h2>Available Tools</h2>

      <ToolButton title="AI Chat" />
      <ToolButton title="Explain Code" />
      <ToolButton title="Generate Documentation" />
      <ToolButton title="Debug Code" />
    </section>
  );
}

export default ToolPanel;