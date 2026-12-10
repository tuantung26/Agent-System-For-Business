"use client";

import {useEffect, useState} from "react";
import {useRouter} from "next/navigation";
import {api} from "../lib/api";

export function saveSession(session) {
  sessionStorage.setItem("assistant-session", JSON.stringify(session));
}

export function useSession() {
  const [session, setSession] = useState(null);
  const router = useRouter();
  useEffect(() => {
    const saved = sessionStorage.getItem("assistant-session");
    if (saved) setSession(JSON.parse(saved));
    else router.replace("/login");
  }, [router]);

  async function logout() {
    try {
      await api("/users/logout", {token: session.token, method: "POST"});
    } finally {
      sessionStorage.removeItem("assistant-session");
      router.replace("/login");
    }
  }
  return {session, logout};
}
