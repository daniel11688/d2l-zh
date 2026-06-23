import Section from "./Section";
import { upDownClass, fmtNum, fmtPct, fmtChange } from "../format";

// 美股大盤：三欄卡片（道瓊 / 標普500 / 那斯達克）+ 一句話摘要。
export default function IndicesSection({ indices, summary }) {
  return (
    <Section title="美股大盤">
      <div className="grid grid-cols-3 gap-2">
        {indices.map((i) => (
          <div key={i.key} className="bg-panel rounded-lg p-3 border border-line">
            <div className="text-[11px] text-neutral-500 truncate">{i.name}</div>
            <div className="font-mono text-lg font-semibold text-white mt-1">
              {fmtNum(i.close)}
            </div>
            <div className={`font-mono text-xs mt-0.5 ${upDownClass(i.change_pct)}`}>
              {fmtChange(i.change)} ({fmtPct(i.change_pct)})
            </div>
          </div>
        ))}
      </div>
      {summary && <p className="text-xs text-neutral-400 mt-3">{summary}</p>}
    </Section>
  );
}
