import { useCountdown } from "../hooks";
import { fmtTime } from "../format";

export default function Header({ date, generatedAt, schedulerNextRun, schedulerRunning, onRefresh, refreshing }) {
  const countdown = useCountdown(schedulerNextRun);

  return (
    <header className="sticky top-0 z-10 bg-terminal/95 backdrop-blur border-b border-line">
      <div className="flex items-center justify-between px-4 py-3">
        {/* Title + scheduler status */}
        <div>
          <div className="flex items-center gap-2">
            <h1 className="text-[15px] font-bold text-white tracking-wide">
              市場科技快報
            </h1>
            {/* 排程器狀態指示點 */}
            <span className="relative flex h-2 w-2">
              {schedulerRunning && (
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-up opacity-60" />
              )}
              <span className={`relative inline-flex h-2 w-2 rounded-full ${schedulerRunning ? "bg-up" : "bg-neutral-600"}`} />
            </span>
          </div>
          <p className="text-[11px] text-neutral-500 mt-0.5 leading-tight">
            {date ? `資料 ${date}` : "—"}
            {generatedAt && ` · 更新 ${fmtTime(generatedAt)}`}
            {countdown && <span className="ml-2 text-neutral-600">{countdown}</span>}
          </p>
        </div>

        {/* 更新按鈕 */}
        <button
          onClick={onRefresh}
          disabled={refreshing}
          aria-label="立即更新"
          className={`
            flex items-center gap-1.5 text-xs font-mono px-3 py-1.5 rounded-lg border
            transition active:scale-95 disabled:opacity-40
            ${refreshing
              ? "border-up/30 text-up bg-up/5"
              : "border-line text-neutral-300 hover:bg-panel hover:border-neutral-500"}
          `}
        >
          <span className={refreshing ? "animate-spin-slow inline-block" : ""}>↻</span>
          <span>{refreshing ? "更新中" : "更新"}</span>
        </button>
      </div>
    </header>
  );
}
