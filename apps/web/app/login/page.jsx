"use client";

import {useState} from "react";
import {useRouter} from "next/navigation";
import {api} from "../../lib/api";
import {saveSession} from "../../hooks/useSession";

export default function LoginPage() {
  const router = useRouter();
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function submit(event) {
    event.preventDefault();
    setError("");
    setBusy(true);
    try {
      const fields = Object.fromEntries(new FormData(event.currentTarget));
      saveSession(await api("/users/login", {body: fields}));
      router.replace("/chat");
    } catch (error) {
      setError(error.message);
    } finally {
      setBusy(false);
    }
  }

  return <main className="login">
    <h1>Enterprise Assistant</h1>
    <form className="stack" onSubmit={submit}>
      <label>Tài khoản<select name="username" defaultValue="mai">
        <option value="mai">Mai · Quản trị ACME</option>
        <option value="an">An · Nhân viên ACME</option>
        <option value="linh">Linh · Nhân viên Orbit</option>
      </select></label>
      <label>Mật khẩu demo<input name="password" type="password" defaultValue="demo123" required /></label>
      <button disabled={busy}>Đăng nhập</button>
      {error && <p role="alert">{error}</p>}
    </form>
  </main>;
}
