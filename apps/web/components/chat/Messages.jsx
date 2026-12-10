export function Messages({messages}) {
  return <div className="messages" aria-live="polite">
    {messages.map((message, index) => <article className={"message " + message.role} key={index}>
      <strong>{message.role === "user" ? "Bạn" : "Trợ lý"}</strong>
      <p>{message.text}</p>
    </article>)}
  </div>;
}
