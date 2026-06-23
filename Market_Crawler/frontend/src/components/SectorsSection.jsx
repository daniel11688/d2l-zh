import Section from "./Section";
import { upDownClass, fmtPct } from "../format";

// 類股表現摘要（架構文件 §5.6 Priority 3）。以橫條呈現資金輪動方向。
export default function SectorsSection({ sectors }) {
  if (!sectors?.length) return null;
  const max = Math.max(...sectors.map((s) => Math.abs(s.change_pct || 0)), 1);

  return (
    <Section title="類股表現">
      <div className="space-y-2">
        {sectors.map((s) => {
          const pct = s.change_pct || 0;
          const width = `${(Math.abs(pct) / max) * 100}%`;
          return (
            <div key={s.key} className="flex items-center gap-2">
              <div className="w-16 text-xs text-neutral-400 shrink-0">{s.name}</div>
              <div className="flex-1 h-4 bg-panel rounded relative overflow-hidden">
                <div
                  className={`h-full ${pct >= 0 ? "bg-up/40" : "bg-down/40"}`}
                  style={{ width }}
                />
              </div>
              <div className={`w-14 text-right font-mono text-xs ${upDownClass(pct)}`}>
                {fmtPct(pct)}
              </div>
            </div>
          );
        })}
      </div>
    </Section>
  );
}
