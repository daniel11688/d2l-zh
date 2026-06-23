import { useEffect, useState } from "react";
import { getHistory } from "../api";
import { upDownClass, fmtPct, fmtNum } from "../format";

// 迷你火花圖：以方塊條顯示 SP500 近期漲跌趨勢。
function Sparkline({ rows }) {
  const vals = rows.map(r => r.sp500_pct ?? 0).reverse(); // 舊 → 新
  const max = Math.max(...vals.map(Math.abs), 0.1);
  return (
    <div className="flex items-end gap-0.5 h-8">
      {vals.map((v, i) => {
        const h = Math.max(Math.round((Math.abs(v) / max) * 28), 4);
        return (
          <div
            key={i}
            className={`w-1.5 rounded-sm ${v >= 0 ? "bg-up/60" : "bg-down/60"}`}
            style={{ height: h }}
          />
        );
      })}
    </div>
  );
}

export default function HistoryPage({ onSelectDate }) {
  const [rows, setRows] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    setLoading(true);
    getHistory(60)
      .then(data => { setRows(data); setLoading(false); })
      .catch(e => { setError(e.message); setLoading(false); });
  }, []);

  if (loading) {
    return (
      <div className="px-4 pt-6 space-y-3 animate-fade-in">
        {[...Array(6)].map((_, i) => (
          <div key={i} className="skeleton h-12 rounded-lg" />
        ))}
      </div>
    );
  }

  if (error) {
    return (
      <div className="m-4 p-3 rounded border border-down/30 bg-down/5 text-down text-sm">
        {error}
      </div>
    );
  }

  if (!rows.length) {
    return (
      <div className="p-8 text-center text-neutral-500 text-sm">
        尚無歷史紀錄。請先在快報頁按「更新」取得第一筆資料。
      </div>
    );
  }

  return (
    <div className="animate-fade-in">
      {/* SP500 趨勢圖 */}
      <div className="px-4 pt-5 pb-3 border-b border-line">
        <div className="text-[11px] text-neutral-500 mb-2 tracking-widest uppercase">
          標普500 近期走勢
        </div>
        <Sparkline rows={rows.slice(0, 20)} />
      </div>

      {/* 標頭列 */}
      <div className="flex items-center px-4 py-2 border-b border-line text-[10px] text-neutral-600 uppercase tracking-wider">
        <span className="flex-1">日期</span>
        <span className="w-20 text-right">標普500</span>
        <span className="w-16 text-right">那斯達克</span>
        <span className="w-10 text-right">新聞</span>
      </div>

      {/* 歷史列表 */}
      <div className="divide-y divide-line">
        {rows.map(r => (
          <button
            key={r.date}
            onClick={() => onSelectDate(r.date)}
            className="w-full flex items-center px-4 py-3 hover:bg-panel active:bg-panel/80 transition text-left"
          >
            <div className="flex-1">
              <span className="font-mono text-sm text-white">{r.date}</span>
              {r.status !== "published" && (
                <span className="ml-2 text-[10px] text-neutral-600">[{r.status}]</span>
              )}
            </div>
            {/* SP500 */}
            <div className="w-20 text-right">
              <div className="font-mono text-sm text-white">{r.sp500_close != null ? fmtNum(r.sp500_close) : "—"}</div>
              <div className={`font-mono text-[11px] ${upDownClass(r.sp500_pct)}`}>
                {r.sp500_pct != null ? fmtPct(r.sp500_pct) : ""}
              </div>
            </div>
            {/* 那斯達克 */}
            <div className={`w-16 text-right font-mono text-[12px] ${upDownClass(r.nasdaq_pct)}`}>
              {r.nasdaq_pct != null ? fmtPct(r.nasdaq_pct) : "—"}
            </div>
            {/* 新聞數 */}
            <div className="w-10 text-right text-[11px] text-neutral-500 font-mono">
              {(r.fin_news_count ?? 0) + (r.tech_news_count ?? 0)}
            </div>
            <span className="ml-2 text-neutral-700 text-xs">›</span>
          </button>
        ))}
      </div>
    </div>
  );
}
