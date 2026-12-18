"use client";

import Link from "next/link";
import {useMemo, useState} from "react";

const layers = [
  {id: "web", label: "Web UI", eyebrow: "01 · Experience", title: "Next.js workspace", desc: "Nơi người dùng chat, upload tài liệu và duyệt các thao tác có side effect.", files: ["apps/web/app/chat/page.jsx", "apps/web/components/approval/Approval.jsx"], color: "mint"},
  {id: "api", label: "API", eyebrow: "02 · Gateway", title: "FastAPI + SSE", desc: "Xác thực request, kiểm tra quyền sở hữu thread và stream từng stage về browser.", files: ["apps/api/api/v1/chat.py", "src/assistant/services/chat.py"], color: "blue"},
  {id: "graph", label: "Graph", eyebrow: "03 · Orchestration", title: "LangGraph supervisor", desc: "Chọn agent, giữ state, dừng ở approval và resume từ checkpoint.", files: ["src/assistant/graph/builder.py", "src/assistant/graph/state.py"], color: "violet"},
  {id: "agents", label: "Agents", eyebrow: "04 · Reasoning", title: "6 specialist agents", desc: "HR, IT, RAG, Data, Email/Calendar và General phối hợp theo queue.", files: ["src/assistant/agents/", "configs/agents.yaml"], color: "amber"},
  {id: "tools", label: "Tools", eyebrow: "05 · Guardrails", title: "Registry + RBAC", desc: "Allowlist tool, permission, approval policy và audit trước khi gọi hệ thống.", files: ["configs/tools.yaml", "src/assistant/mcp_client/executor.py"], color: "rose"},
  {id: "mcp", label: "MCP", eyebrow: "06 · Integration", title: "6 MCP servers", desc: "HR, IT, Documents, Database, Email và Calendar — boundary tới hệ thống ngoài.", files: ["mcp_servers/", "mcp_servers/shared/auth.py"], color: "cyan"},
];

const scenarios = {
  leave: {
    label: "Ngày phép + chính sách", icon: "✦", prompt: "Tôi còn bao nhiêu ngày phép và chính sách nghỉ phép ra sao?", tone: "mint",
    steps: [
      ["context", "Context", "Gắn user, tenant và thread vào state."],
      ["supervisor", "Supervisor", "Đọc keyword và xếp HR vào queue."],
      ["hr", "HR Agent", "Lập kế hoạch gọi get_leave_balance + get_leave_policy."],
      ["mcp", "HR MCP", "Kiểm tra chữ ký, permission rồi trả dữ liệu demo."],
      ["final", "Final response", "Agent tổng hợp hai kết quả thành câu trả lời."],
    ],
  },
  approval: {
    label: "Gửi email cần duyệt", icon: "◈", prompt: "Gửi email: Tôi đã đọc cẩm nang", tone: "amber",
    steps: [
      ["context", "Context", "Nhận diện actor và thread hiện tại."],
      ["supervisor", "Supervisor", "Route yêu cầu tới Email Agent."],
      ["email", "Email Agent", "Chuẩn bị call send_email với nội dung đã được kiểm soát."],
      ["approval", "Human approval", "LangGraph interrupt() — UI hiển thị hộp duyệt."],
      ["mcp", "Email MCP", "Chỉ gọi sau khi approve; action_id chống replay."],
      ["final", "Final response", "Audit ghi nhận thao tác và trả kết quả."],
    ],
  },
  rag: {
    label: "Tìm trong tài liệu", icon: "⌁", prompt: "Tra tài liệu về làm việc từ xa", tone: "violet",
    steps: [
      ["context", "Context", "Xác định tenant và quyền đọc tài liệu."],
      ["supervisor", "Supervisor", "Route sang RAG Agent."],
      ["rag", "RAG Agent", "Embed câu hỏi bằng multilingual-e5-small."],
      ["filter", "ACL filter", "SQLite lọc chunk được phép đọc trước khi ranking."],
      ["qdrant", "Qdrant", "Tìm vector gần nhất và gắn citation vào kết quả."],
      ["final", "Final response", "Trả lời kèm nguồn [tài liệu, đoạn]."],
    ],
  },
};

const nodeDetails = {
  context: {title: "Context node", body: "Chuẩn hóa request thành AgentState: messages, user_id, tenant_id, thread_id và task.", path: "src/assistant/graph/nodes/context_node.py"},
  supervisor: {title: "Supervisor node", body: "Route theo cấu hình, giới hạn số bước và chọn specialist tiếp theo.", path: "src/assistant/graph/nodes/supervisor.py"},
  hr: {title: "HR specialist", body: "Tool plan được lọc bởi agent allowlist và RBAC trước khi chạy.", path: "src/assistant/agents/hr/agent.py"},
  email: {title: "Email specialist", body: "Các tool ghi dữ liệu luôn trả pending approval thay vì gọi ngay.", path: "src/assistant/agents/email/agent.py"},
  rag: {title: "RAG specialist", body: "Retriever chỉ ranking trên những chunk đã qua tenant/document ACL.", path: "src/assistant/rag/retriever.py"},
  approval: {title: "Approval node", body: "interrupt() đóng băng graph; Command(resume=...) tiếp tục cùng checkpoint.", path: "src/assistant/graph/nodes/approval_node.py"},
  mcp: {title: "MCP boundary", body: "Executor ký actor, mở session, timeout call và ghi audit kết quả.", path: "src/assistant/mcp_client/executor.py"},
  filter: {title: "Permission filter", body: "Quyền được áp dụng trước retrieval — không để vector search quyết định ACL.", path: "src/assistant/rag/retriever.py"},
  qdrant: {title: "Vector search", body: "Embedding local và Qdrant local giúp demo chạy offline sau lần tải model đầu tiên.", path: "src/assistant/rag/vector_store.py"},
  final: {title: "Final response", body: "Các agent result được hợp nhất và stream về browser bằng SSE event answer.", path: "src/assistant/graph/nodes/final_response.py"},
};

function Pill({children, tone = "neutral"}) { return <span className={`lab-pill ${tone}`}>{children}</span>; }

export default function LearnPage() {
  const [scenario, setScenario] = useState("approval");
  const [step, setStep] = useState(0);
  const [selected, setSelected] = useState("approval");
  const [tab, setTab] = useState("journey");
  const active = scenarios[scenario];
  const current = active.steps[Math.min(step, active.steps.length - 1)];
  const detail = nodeDetails[selected] || nodeDetails.approval;
  const progress = Math.round(((step + 1) / active.steps.length) * 100);
  const status = useMemo(() => step >= active.steps.length - 1 ? "complete" : "running", [step, active.steps.length]);

  function chooseScenario(id) { setScenario(id); setStep(0); setSelected(scenarios[id].steps[0][0]); }
  function advance() { setStep(value => Math.min(value + 1, active.steps.length - 1)); }
  function reset() { setStep(0); setSelected(active.steps[0][0]); }

  return <main className="lab-shell">
    <header className="lab-topbar">
      <Link className="lab-brand" href="/learn"><span className="brand-mark">✳</span><span>Enterprise<br /><b>Assistant Lab</b></span></Link>
      <nav className="lab-nav" aria-label="Lab navigation">
        <button className={tab === "journey" ? "active" : ""} onClick={() => setTab("journey")}>Journey</button>
        <button className={tab === "map" ? "active" : ""} onClick={() => setTab("map")}>Architecture map</button>
        <button className={tab === "glossary" ? "active" : ""} onClick={() => setTab("glossary")}>Glossary</button>
      </nav>
      <div className="lab-actions"><Pill tone="live"><span className="pulse" /> local demo</Pill><Link href="/chat" className="lab-chat-link">Open chat ↗</Link></div>
    </header>

    <section className="lab-hero">
      <div className="lab-hero-copy"><Pill tone="violet">INTERACTIVE FIELD GUIDE · v0.1</Pill><h1>See the assistant<br /><em>think in layers.</em></h1><p>Không chỉ chat với AI. Hãy step through từng node, xem quyền được kiểm tra ở đâu, và khám phá cách một câu hỏi đi từ UI đến MCP.</p><div className="hero-actions"><button className="primary" onClick={() => {setTab("journey"); document.getElementById("journey")?.scrollIntoView({behavior: "smooth"});}}>Start the journey <span>↓</span></button><Link href="/chat" className="secondary">Try the real chat <span>↗</span></Link></div></div>
      <div className="hero-orbit" aria-label="System overview"><div className="orbit-glow" /><div className="orbit orbit-one"><span>RAG</span><span>MCP</span></div><div className="orbit orbit-two"><span>RBAC</span><span>GRAPH</span></div><div className="orbit-core"><strong>AI</strong><small>assistant</small></div><div className="orbit-label">from question<br /><b>to action</b></div></div>
    </section>

    <div className="lab-content">
      <div className="lab-stats"><div><strong>06</strong><span>specialist agents</span></div><div><strong>18</strong><span>registered tools</span></div><div><strong>02</strong><span>security gates</span></div><div><strong>01</strong><span>shared graph state</span></div></div>

      {tab === "journey" && <section id="journey" className="journey-section">
        <div className="section-heading"><div><Pill tone="amber">01 · WALK THE FLOW</Pill><h2>Pick a story. Run the pipeline.</h2></div><p>Chọn một scenario và tiến từng bước như đang debug một production trace.</p></div>
        <div className="scenario-picker">{Object.entries(scenarios).map(([id, item]) => <button key={id} className={`scenario-card ${scenario === id ? "chosen" : ""}`} onClick={() => chooseScenario(id)}><span className={`scenario-icon ${item.tone}`}>{item.icon}</span><span><b>{item.label}</b><small>{item.prompt}</small></span><i>→</i></button>)}</div>
        <div className="trace-card">
          <div className="trace-head"><div><span className="trace-kicker"><span className="pulse" /> LIVE TRACE</span><h3>{active.prompt}</h3></div><div className="trace-meta"><Pill tone={status === "complete" ? "live" : "amber"}>{status === "complete" ? "completed" : "running"}</Pill><span>{step + 1} / {active.steps.length} stages</span></div></div>
          <div className="trace-progress"><span style={{width: `${progress}%`}} /></div>
          <div className="trace-body"><div className="trace-rail">{active.steps.map((item, index) => <button key={`${item[0]}-${index}`} onClick={() => {setStep(index); setSelected(item[0]);}} className={`trace-step ${index === step ? "current" : ""} ${index < step ? "done" : ""}`}><span className="step-dot">{index < step ? "✓" : index + 1}</span><span><b>{item[1]}</b><small>{item[2]}</small></span></button>)}</div><div className="trace-inspector"><div className="inspector-top"><Pill tone={active.tone}>CURRENT NODE</Pill><span>state.update</span></div><div className="node-symbol">{current[0] === "approval" ? "◈" : current[0] === "mcp" ? "⌁" : "✦"}</div><h4>{current[1]}</h4><p>{current[2]}</p><div className="fake-code"><span className="code-dim">// graph event</span><br /><span className="code-key">node</span>: <span className="code-string">&quot;{current[0]}&quot;</span><br /><span className="code-key">status</span>: <span className="code-string">&quot;{status}&quot;</span></div><div className="trace-buttons"><button className="primary small" disabled={status === "complete"} onClick={advance}>{status === "complete" ? "Flow complete ✓" : "Next stage →"}</button><button className="secondary small" onClick={reset}>Reset</button></div></div></div>
        </div>
      </section>}

      {tab === "map" && <section className="map-section"><div className="section-heading"><div><Pill tone="cyan">02 · SYSTEM MAP</Pill><h2>One request, six boundaries.</h2></div><p>Click vào mỗi layer để xem code entry point và trách nhiệm của nó.</p></div><div className="map-grid">{layers.map((layer, index) => <button key={layer.id} className={`map-layer ${layer.color} ${selected === layer.id ? "selected" : ""}`} onClick={() => setSelected(layer.id)}><span className="layer-index">0{index + 1}</span><span className="layer-icon">{["⌘", "⇄", "◎", "✦", "⌘", "⌁"][index]}</span><span><small>{layer.eyebrow}</small><b>{layer.title}</b><em>{layer.desc}</em></span><span className="layer-arrow">↗</span></button>)}</div><div className="map-detail"><div><Pill tone="violet">SELECTED LAYER</Pill><h3>{layers.find(layer => layer.id === selected)?.title || detail.title}</h3><p>{layers.find(layer => layer.id === selected)?.desc || detail.body}</p></div><div className="file-stack">{(layers.find(layer => layer.id === selected)?.files || [detail.path]).map(file => <code key={file}>⌁ {file}</code>)}</div></div></section>}

      {tab === "glossary" && <section className="glossary-section"><div className="section-heading"><div><Pill tone="rose">03 · FIELD NOTES</Pill><h2>Words worth knowing.</h2></div><p>Một cheat sheet nhỏ để đọc code không bị lạc.</p></div><div className="glossary-grid">{[["Supervisor", "Bộ điều phối. Không trực tiếp làm nghiệp vụ; nó xếp agent vào queue."],["AgentState", "State dùng chung của LangGraph: messages, user, tenant, queue, pending và final answer."],["MCP", "Boundary chuẩn hóa để agent gọi tool ở hệ thống bên ngoài với auth và schema rõ ràng."],["RAG", "Retrieval-Augmented Generation: tìm context phù hợp trước khi tạo câu trả lời."],["Approval", "Human-in-the-loop. Graph tạm dừng trước side effect và chỉ resume khi người dùng đồng ý."],["Tenant scope", "Rào chắn dữ liệu giữa các tổ chức. ACL được lọc trước cả vector ranking."]].map(([term, desc]) => <article key={term}><span>✳</span><h3>{term}</h3><p>{desc}</p></article>)}</div></section>}

      <section className="explore-banner"><div><Pill tone="mint">READY TO EXPLORE?</Pill><h2>Giờ hãy thử phá vỡ nó.</h2><p>Đăng nhập bằng <code>mai / demo123</code>, gửi một yêu cầu cần approval, rồi quay lại xem audit trail.</p></div><Link href="/chat" className="primary">Launch workspace ↗</Link></section>
      <footer className="lab-footer"><span>Enterprise Assistant Lab</span><span>Built for curious engineers · local first</span><span>LangGraph · MCP · RAG</span></footer>
    </div>
  </main>;
}
