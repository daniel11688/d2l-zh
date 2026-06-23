const BASE = import.meta.env.VITE_API_BASE || "";

async function _fetch(path, options) {
  const res = await fetch(`${BASE}${path}`, options);
  if (!res.ok) {
    const msg = await res.text().catch(() => res.statusText);
    throw new Error(msg || `HTTP ${res.status}`);
  }
  return res.json();
}

export const getLatestReport    = ()     => _fetch("/api/report/latest");
export const getReportByDate    = (date) => _fetch(`/api/report/${date}`);
export const refreshReport      = ()     => _fetch("/api/refresh", { method: "POST" });
export const getHistory         = (n=30) => _fetch(`/api/reports?limit=${n}`);
export const getSchedulerStatus = ()     => _fetch("/api/scheduler/status");
export const triggerScheduler   = ()     => _fetch("/api/scheduler/trigger", { method: "POST" });
export const getConfig          = ()     => _fetch("/api/config");
export const getHealth          = ()     => _fetch("/api/health");
