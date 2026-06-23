import Section from "./Section";
import { upDownClass, fmtNum, fmtPct } from "../format";

// 持股 / ETF 追蹤列表（架構文件 §2.1）。NAV 不可靠者標 ⚠️（§4 已知限制）。
export default function HoldingsSection({ holdings }) {
  return (
    <Section title="持股 / ETF 追蹤">
      <div className="divide-y divide-line">
        {holdings.map((h) => (
          <div key={h.symbol} className="flex items-center justify-between py-2.5">
            <div className="min-w-0 pr-2">
              <div className="font-mono text-sm text-white">
                {h.symbol}
                {!h.reliable && <span className="ml-1 text-amber-400">⚠️</span>}
              </div>
              <div className="text-[11px] text-neutral-500 truncate">{h.name}</div>
              {h.note && (
                <div className="text-[10px] text-neutral-600 truncate">{h.note}</div>
              )}
            </div>
            <div className="text-right shrink-0">
              <div className="font-mono text-sm text-white">{fmtNum(h.close)}</div>
              <div className={`font-mono text-xs ${upDownClass(h.change_pct)}`}>
                {fmtPct(h.change_pct)}
              </div>
              {h.as_of && (
                <div className="text-[10px] text-neutral-600">截至 {h.as_of}</div>
              )}
            </div>
          </div>
        ))}
      </div>
    </Section>
  );
}
