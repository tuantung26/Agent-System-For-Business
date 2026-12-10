"use client";

import Link from "next/link";
import {useEffect, useState} from "react";
import {useSession} from "../../hooks/useSession";
import {api, stream} from "../../lib/api";
import {Messages} from "../../components/chat/Messages";
import {Approval} from "../../components/approval/Approval";
import {Conversations} from "../../components/sidebar/Conversations";
import {Documents} from "../../components/upload/Documents";

const examples = [
  "Tôi còn bao nhiêu ngày phép và chính sách nghỉ phép ra sao?",
  "VPN bị lỗi, tôi cần làm gì?",
  "Tra tài liệu về làm việc từ xa",
  "Xem báo cáo hoạt động",
  "Gửi email: Tôi đã đọc cẩm nang",
  "Xem lịch",
];

export default function ChatPage() {
  const {session, logout} = useSession();
  const [threads, setThreads] = useState([]);
  const [documents, setDocuments] = useState([]);
  const [selected, setSelected] = useState(null);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [approval, setApproval] = useState(null);
  const [stages, setStages] = useState([]);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  const token = session?.token;
  useEffect(() => {
    if (!token) return;
    Promise.all([api("/conversations", {token}), api("/documents", {token})])
      .then(([threads, documents]) => {setThreads(threads); setDocuments(documents);})
      .catch(error => setError(error.message));
  }, [token]);

  async function selectThread(id) {
    setBusy(true);
    setError("");
    try {
      const history = await api("/conversations/" + id, {token});
      setSelected(id);
      setMessages(history.messages);
      setApproval(history.approval);
      setStages([]);
      setInput("");
    } catch (error) {
      setError(error.message);
    } finally {
      setBusy(false);
    }
  }

  function newChat() {
    setSelected(null);
    setMessages([]);
    setApproval(null);
    setInput("");
    setStages([]);
    setError("");
  }

  async function run(path, body) {
    setBusy(true);
    setError("");
    setStages([]);
    let threadId = selected;
    try {
      if (!threadId) {
        const thread = await api("/conversations", {token, method: "POST"});
        threadId = thread.id;
        setSelected(threadId);
      }
      await stream(path, {token, body: {...body, thread_id: threadId}}, (event, data) => {
        if (event === "stage") setStages(stages => [...stages, data.node]);
        if (event === "approval") setApproval(data);
        if (event === "error") setError(data.message);
      });
      const [history, threads] = await Promise.all([
        api("/conversations/" + threadId, {token}), api("/conversations", {token}),
      ]);
      setMessages(history.messages);
      setApproval(history.approval);
      setThreads(threads);
    } catch (error) {
      setError(error.message);
    } finally {
      setBusy(false);
    }
  }

  function send(event) {
    event.preventDefault();
    const message = input.trim();
    if (!message || busy || approval) return;
    setInput("");
    run("/chat", {message});
  }

  if (!session) return <main className="plain">Đang tải phiên…</main>;

  return <div className="workspace">
    <aside className="sidebar">
      <div className="account">
        <strong>{session.user.name}</strong>
        <span>{session.user.tenant.toUpperCase()} · {session.user.department} · {session.user.role === "admin" ? "Quản trị" : "Nhân viên"}</span>
      </div>
      <Conversations threads={threads} selected={selected} busy={busy} onSelect={selectThread} onNew={newChat} />
      <Documents token={token} documents={documents} onUpload={async () => setDocuments(await api("/documents", {token}))} />
      <nav className="account-nav">
        {session.user.role === "admin" && <Link href="/admin">Nhật ký công cụ</Link>}
        <button className="quiet" onClick={logout}>Đăng xuất</button>
      </nav>
    </aside>
    <main className="chat">
      <h1>Enterprise Assistant</h1>
      {messages.length === 0 && <section className="examples" aria-label="Câu hỏi mẫu">
        {examples.map(example => <button key={example} className="quiet" disabled={busy || !!approval}
          onClick={() => setInput(example)}>{example}</button>)}
      </section>}
      <Messages messages={messages} />
      {stages.length > 0 && <p className="stages" aria-live="polite">Luồng xử lý · {stages.join(" → ")}</p>}
      {approval && <Approval approval={approval} busy={busy}
        onDecide={approved => run("/approvals", {approval_id: approval.id, approved})} />}
      {error && <p className="error" role="alert">{error}</p>}
      <form className="composer" onSubmit={send}>
        <label htmlFor="message">Câu hỏi</label>
        <textarea id="message" rows={2} maxLength={3000} value={input} onChange={event => setInput(event.target.value)} />
        <button disabled={busy || !!approval || !input.trim()}>{busy ? "Đang xử lý…" : "Gửi"}</button>
      </form>
    </main>
  </div>;
}
