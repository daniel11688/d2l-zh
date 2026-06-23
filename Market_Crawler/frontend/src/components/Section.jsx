// 區塊容器：統一的標題分隔線樣式（架構文件 §2.1 版面結構）。
export default function Section({ title, children, action }) {
  return (
    <section className="px-4 py-5 border-b border-line">
      <div className="flex items-center justify-between mb-3">
        <h2 className="text-sm font-bold tracking-widest text-neutral-400 uppercase">
          {title}
        </h2>
        {action}
      </div>
      {children}
    </section>
  );
}
