"use client";

import {useState} from "react";
import {api} from "../../lib/api";

export function Documents({token, documents, onUpload}) {
  const [status, setStatus] = useState("");

  async function upload(event) {
    event.preventDefault();
    const form = event.currentTarget;
    const fields = new FormData(form);
    const file = fields.get("file");
    setStatus("Đang lập chỉ mục…");
    try {
      if (!/\.(txt|md)$/i.test(file.name) || file.size > 120000) {
        throw new Error("Chọn tệp .txt hoặc .md, tối đa 120 KB.");
      }
      await api("/documents", {token, body: {
        title: file.name, text: await file.text(), visibility: fields.get("visibility"),
      }});
      form.reset();
      await onUpload();
      setStatus("Đã lập chỉ mục tài liệu.");
    } catch (error) {
      setStatus(error.message);
    }
  }

  return <details>
    <summary>Tài liệu ({documents.length})</summary>
    {documents.length > 0 && <ul className="documents">
      {documents.map(document => <li key={document.id}>{document.title}</li>)}
    </ul>}
    <form onSubmit={upload} className="stack upload">
      <label>Tệp .txt hoặc .md<input name="file" type="file" accept=".txt,.md" required /></label>
      <label>Chia sẻ<select name="visibility">
        <option value="private">Chỉ mình tôi</option>
        <option value="department">Trong phòng ban</option>
        <option value="tenant">Trong tổ chức</option>
      </select></label>
      <button className="quiet">Tải lên</button>
    </form>
    {status && <p role="status">{status}</p>}
  </details>;
}
