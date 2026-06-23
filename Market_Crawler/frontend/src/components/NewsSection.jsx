import Section from "./Section";
import { fmtTime, categoryColor } from "../format";

// 金融 / 科技新聞卡片列表（架構文件 §2.1）。
// 科技新聞含類別色標；每則保留原文連結（§5.2 補強）。
export default function NewsSection({ title, items, showCategory }) {
  if (!items?.length) return null;
  return (
    <Section title={title}>
      <div className="space-y-3">
        {items.map((n, idx) => (
          <article key={idx} className="bg-panel rounded-lg p-3 border border-line">
            <div className="flex items-start gap-2">
              {showCategory && n.category && (
                <span
                  className={`text-[10px] px-1.5 py-0.5 rounded shrink-0 ${categoryColor(
                    n.category
                  )}`}
                >
                  {n.category}
                </span>
              )}
              <h3 className="text-sm font-medium text-white leading-snug">
                {n.url ? (
                  <a href={n.url} target="_blank" rel="noreferrer" className="hover:underline">
                    {n.title}
                  </a>
                ) : (
                  n.title
                )}
              </h3>
            </div>
            {n.summary && (
              <p className="text-xs text-neutral-400 mt-1.5 leading-relaxed">{n.summary}</p>
            )}
            <div className="text-[10px] text-neutral-600 mt-2 font-mono">
              {n.source}　|　{fmtTime(n.time)}
            </div>
          </article>
        ))}
      </div>
    </Section>
  );
}
