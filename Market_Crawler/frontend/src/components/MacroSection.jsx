import Section from "./Section";
import { upDownClass, fmtNum, fmtPct } from "../format";

// 總體經濟 + 市場情緒指標（架構文件 §2.1 + §5.1 補強）。
export default function MacroSection({ macro, sentiment }) {
  return (
    <Section title="總體經濟">
      <div className="grid grid-cols-2 gap-2">
        {macro.map((m) => (
          <div key={m.key} className="bg-panel rounded-lg p-3 border border-line">
            <div className="text-[11px] text-neutral-500">{m.name}</div>
            <div className="font-mono text-base font-semibold text-white mt-1">
              {m.value}
            </div>
            <div className="text-[10px] text-neutral-600 mt-0.5">
              {m.note}
              {m.as_of && `　${m.as_of}`}
            </div>
          </div>
        ))}
      </div>

      {sentiment?.length > 0 && (
        <>
          <div className="text-[11px] tracking-widest text-neutral-600 mt-4 mb-2 uppercase">
            市場情緒
          </div>
          <div className="grid grid-cols-3 gap-2">
            {sentiment.map((s) => (
              <div key={s.key} className="bg-panel rounded-lg p-3 border border-line">
                <div className="text-[11px] text-neutral-500 truncate">{s.name}</div>
                <div className="font-mono text-base font-semibold text-white mt-1">
                  {fmtNum(s.close)}
                </div>
                <div className={`font-mono text-xs mt-0.5 ${upDownClass(s.change_pct)}`}>
                  {fmtPct(s.change_pct)}
                </div>
              </div>
            ))}
          </div>
        </>
      )}
    </Section>
  );
}
