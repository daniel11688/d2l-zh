// 後端 API 封裝。開發時透過 Vite proxy 轉發到 FastAPI。
const BASE = import.meta.env.VITE_API_BASE || "";

export async function getLatestReport() {
  const res = await fetch(`${BASE}/api/report/latest`);
  if (!res.ok) throw new Error(`讀取最新報告失敗（${res.status}）`);
  return res.json();
}

export async function refreshReport() {
  const res = await fetch(`${BASE}/api/refresh`, { method: "POST" });
  if (!res.ok) throw new Error(`更新失敗（${res.status}）`);
  return res.json();
}

export async function getHistory(limit = 30) {
  const res = await fetch(`${BASE}/api/reports?limit=${limit}`);
  if (!res.ok) throw new Error(`讀取歷史失敗（${res.status}）`);
  return res.json();
}
