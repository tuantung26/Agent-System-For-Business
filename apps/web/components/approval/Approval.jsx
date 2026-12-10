export function Approval({approval, onDecide, busy}) {
  return <section className="approval">
    <h2>{approval.description}</h2>
    {Object.entries(approval.arguments).map(([key, value]) => <p className="preview" key={key}>{value}</p>)}
    <div className="actions">
      <button disabled={busy} onClick={() => onDecide(true)}>Phê duyệt</button>
      <button disabled={busy} className="quiet" onClick={() => onDecide(false)}>Từ chối</button>
    </div>
  </section>;
}
