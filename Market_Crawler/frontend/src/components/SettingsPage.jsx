import { useEffect, useState } from "react";
import { getConfig, getHealth, getSchedulerStatus, triggerScheduler } from "../api";
import { fmtTime } from "../format";
import { useCountdown } from "../hooks";
import { useToast } from "../ToastContext";

function InfoRow({ label, value, valueClass = "text-neutral-300" }) {
  return (
    <div className="flex items-center justify-between py-2.5 border-b border-line last:border-0">
      <span className="text-xs text-neutral-500">{label}</span>
      <span className={`text-xs font-mono ${valueClass}`}>{value ?? "—"}</span>
    </div>
  );
}

function Card({ title, children }) {
  return (
    <div className="mx-4 mt-4 rounded-xl border border-line bg-panel overflow-hidden">
      <div className="px-4 py-3 border-b border-line">
        <h2 className="text-xs font-bold tracking-widest text-neutral-400 uppercase">{title}</h2>
      </div>
      <div className="px-4">{children}</div>
    </div>
  );
}

export default function SettingsPage() {
  const toast = useToast();
  const [sched, setSched] = useState(null);
  const [cfg, setCfg] = useState(null);
  const [health, setHealth] = useState(null);
  const [triggering, setTriggering] = useState(false);
  const [loading, setLoading] = useState(true);

  const countdown = useCountdown(sched?.next_run);

  const load = () => {
    setLoading(true);
    Promise.all([getSchedulerStatus(), getConfig(), getHealth()])
      .then(([s, c, h]) => { setSched(s); setCfg(c); setHealth(h); })
      .catch(e => toast(e.message, "error"))
      .finally(() => setLoading(false));
  };

  useEffect(load, []);

  const handleTrigger = async () => {
    setTriggering(true);
    try {
      await triggerScheduler();
      toast("更新完成！", "success");
      load();
    } catch (e) {
      toast(e.message, "error");
    } finally {
      setTriggering(false);
    }
  };

  if (loading && !sched) {
    return (
      <div className="px-4 pt-6 space-y-3 animate-fade-in">
        {[...Array(3)].map((_, i) => <div key={i} className="skeleton h-28 rounded-xl" />)}
      </div>
    );
  }

  const lastRun = sched?.last_run;

  return (
    <div className="animate-fade-in pb-6">

      {/* ── 排程器 ────────────────────────────── */}
      <Card title="排程器">
        {/* 狀態指示圈 */}
        <div className="flex items-center gap-4 py-4 border-b border-line">
          <div className="relative flex items-center justify-center">
            <span className={`w-14 h-14 rounded-full border-2 flex items-center justify-center text-2xl
              ${sched?.running ? "border-up/40 bg-up/5" : "border-neutral-700 bg-neutral-900"}`}>
              {sched?.running ? "⏱" : "⏸"}
            </span>
            {sched?.running && (
              <span className="absolute inset-0 rounded-full border-2 border-up/30 animate-ping" />
            )}
          </div>
          <div>
            <div className={`font-bold text-sm ${sched?.running ? "text-up" : "text-neutral-500"}`}>
              {sched?.running ? "排程執行中" : "排程已停止"}
            </div>
            {countdown && (
              <div className="text-xs text-neutral-400 mt-0.5">{countdown}</div>
            )}
            {sched?.next_run && (
              <div className="text-[10px] text-neutral-600 font-mono mt-0.5">
                下次：{fmtTime(sched.next_run)}
              </div>
            )}
          </div>
        </div>

        {/* 上次執行 */}
        {lastRun ? (
          <>
            <InfoRow label="上次執行"
              value={fmtTime(lastRun.triggered_at)}
              valueClass={lastRun.status === "success" ? "text-up" : "text-down"} />
            <InfoRow label="執行狀態"
              value={lastRun.status === "success" ? "✓ 成功" : "✕ 失敗"}
              valueClass={lastRun.status === "success" ? "text-up" : "text-down"} />
            <InfoRow label="觸發方式"
              value={lastRun.trigger_type === "manual" ? "手動" : "自動排程"} />
            {lastRun.error_msg && (
              <div className="py-2 text-[11px] text-down/80 break-all">{lastRun.error_msg}</div>
            )}
          </>
        ) : (
          <InfoRow label="上次執行" value="尚未執行" />
        )}

        {/* 立即執行按鈕 */}
        <div className="py-3">
          <button
            onClick={handleTrigger}
            disabled={triggering}
            className={`
              w-full py-2.5 rounded-lg text-sm font-mono font-medium transition
              active:scale-[0.98] disabled:opacity-50
              ${triggering
                ? "bg-up/20 text-up border border-up/30"
                : "bg-accent/10 text-accent border border-accent/30 hover:bg-accent/15"}
            `}
          >
            {triggering ? (
              <span className="flex items-center justify-center gap-2">
                <span className="animate-spin-slow">↻</span> 執行中…
              </span>
            ) : "▶ 立即執行一次"}
          </button>
        </div>
      </Card>

      {/* ── 排程設定 ──────────────────────────── */}
      <Card title="排程設定">
        <InfoRow label="排程時間（UTC）" value={sched?.schedule_utc ? `每日 ${sched.schedule_utc}` : "—"} />
        <InfoRow label="排程時間（台灣）" value={sched?.schedule_tw ? `每日 ${sched.schedule_tw}` : "—"} />
        <div className="py-2.5 text-[10px] text-neutral-600 leading-relaxed">
          調整：設定環境變數 <span className="text-neutral-500 font-mono">MC_SCHEDULE_HOUR</span> 與{" "}
          <span className="text-neutral-500 font-mono">MC_SCHEDULE_MINUTE</span>（UTC），重啟後生效。
        </div>
      </Card>

      {/* ── 資料設定 ──────────────────────────── */}
      <Card title="資料設定">
        <InfoRow
          label="資料模式"
          value={cfg?.live_fetch ? "🌐 實際抓取" : "📦 示範資料"}
          valueClass={cfg?.live_fetch ? "text-up" : "text-amber-400"}
        />
        <InfoRow
          label="FRED API 金鑰"
          value={cfg?.fred_api_key_set ? "已設定" : "未設定（使用示範）"}
          valueClass={cfg?.fred_api_key_set ? "text-up" : "text-neutral-500"}
        />
        <InfoRow
          label="Claude API 金鑰（翻譯）"
          value={cfg?.anthropic_api_key_set ? "已設定" : "未設定（保留原文）"}
          valueClass={cfg?.anthropic_api_key_set ? "text-up" : "text-neutral-500"}
        />
        <div className="py-2.5 text-[10px] text-neutral-600 leading-relaxed">
          啟用實際抓取：設定{" "}
          <span className="text-neutral-500 font-mono">MC_LIVE_FETCH=1</span>，
          並安裝 <span className="text-neutral-500 font-mono">yfinance feedparser requests</span>。
        </div>
      </Card>

      {/* ── 系統資訊 ──────────────────────────── */}
      <Card title="系統資訊">
        <InfoRow
          label="API 狀態"
          value={health?.status === "ok" ? "✓ 正常" : "✕ 異常"}
          valueClass={health?.status === "ok" ? "text-up" : "text-down"}
        />
        <InfoRow label="版本" value={health?.version ?? "—"} />
        <div className="py-2.5 text-[10px] text-neutral-600">
          按下方按鈕重新整理系統狀態。
        </div>
        <div className="pb-3">
          <button
            onClick={load}
            className="w-full py-2 rounded-lg text-xs font-mono text-neutral-400 border border-line hover:bg-panel transition"
          >
            ↻ 重新整理狀態
          </button>
        </div>
      </Card>
    </div>
  );
}
