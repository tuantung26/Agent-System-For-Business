"use client";

import Link from "next/link";
import {useEffect, useState} from "react";
import {useSession} from "../../hooks/useSession";
import {api} from "../../lib/api";

export default function AdminPage() {
  const {session} = useSession();
  const [rows, setRows] = useState(null);
  const [error, setError] = useState("");
  useEffect(() => {
    if (session) api("/admin/audit", {token: session.token}).then(setRows).catch(error => setError(error.message));
  }, [session]);
  return <main className="admin">
    <Link href="/chat">← Quay lại chat</Link>
    <h1>Nhật ký công cụ</h1>
    {error && <p role="alert">{error}</p>}
    {rows?.length === 0 && <p>Chưa có lượt gọi công cụ.</p>}
    {rows?.length > 0 && <table>
      <thead><tr><th>Tài khoản</th><th>Công cụ</th><th>Trạng thái</th><th>Thời gian (UTC)</th></tr></thead>
      <tbody>{rows.map((row, index) => <tr key={index}>
        <td>{row.actor}</td><td>{row.tool}</td><td>{row.status}</td><td>{row.created_at}</td>
      </tr>)}</tbody>
    </table>}
  </main>;
}
