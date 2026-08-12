function ToolButton({ title, onClick }) {
  return (
    <button onClick={onClick}>
      {title}
    </button>
  );
}

export default ToolButton;