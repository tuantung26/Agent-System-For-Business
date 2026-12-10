export function Conversations({threads, selected, busy, onSelect, onNew}) {
  return <section className="stack" aria-label="Hội thoại">
    <button disabled={busy} onClick={onNew}>Hội thoại mới</button>
    {threads.map(thread => <button
      key={thread.id} className="quiet thread" disabled={busy}
      aria-current={selected === thread.id ? "true" : undefined}
      onClick={() => onSelect(thread.id)}>{thread.title}</button>)}
  </section>;
}
