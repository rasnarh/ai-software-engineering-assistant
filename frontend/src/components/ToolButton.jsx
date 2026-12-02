function ToolButton({ title, onClick, active }) {
  return (
    <button className={active ? "tool-button active" : "tool-button"} onClick={onClick}>
      {title}
    </button>
  );
}

export default ToolButton;
