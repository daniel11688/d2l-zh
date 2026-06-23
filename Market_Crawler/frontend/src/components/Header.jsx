import { fmtTime } from "../format";

// sticky 標頭：標題 / 資料日期 / 產生時間 + 更新按鈕（架構文件 §2.1）。
export default function Header({ date, generatedAt, status, onRefresh, refreshing }) {
  return (
    <header className="sticky top-0 z-10 bg-terminal/95 backdrop-blur border-b border-line px-4 py-3">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-base font-bold text-white tracking-wide">
            市場科技快報 <span className="text-up">●</span>
          </h1>
          <p className="text-xs text-neutral-500 mt-0.5">
            資料日期 {date || "—"}　·　產生 {fmtTime(generatedAt)}
            {status && <span className="ml-2 text-neutral-600">[{status}]</span>}
          </p>
        </div>
        <button
          onClick={onRefresh}
          disabled={refreshing}
          className="text-xs font-mono px-3 py-1.5 rounded border border-line text-neutral-300 hover:bg-panel disabled:opacity-40 active:scale-95 transition"
        >
          {refreshing ? "更新中…" : "↻ 更新"}
        </button>
      </div>
    </header>
  );
}
