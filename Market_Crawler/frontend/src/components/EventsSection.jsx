import Section from "./Section";

// 本週重要財報與總經日曆（架構文件 §5.3 Priority 1）。
export default function EventsSection({ events }) {
  if (!events?.length) return null;
  return (
    <Section title="本週重要事件">
      <ul className="space-y-1.5">
        {events.map((e, idx) => (
          <li key={idx} className="flex gap-3 text-sm">
            <span className="font-mono text-neutral-500 w-12 shrink-0">{e.date}</span>
            <span className="text-neutral-300">{e.desc}</span>
          </li>
        ))}
      </ul>
    </Section>
  );
}
