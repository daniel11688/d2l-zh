// 漲跌格式化工具：綠漲紅紅、數字千分位、百分比正負號。
export const upDownClass = (v) =>
  v > 0 ? "text-up" : v < 0 ? "text-down" : "text-neutral-400";

export const fmtNum = (v) =>
  v == null ? "—" : v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });

export const fmtPct = (v) =>
  v == null ? "—" : `${v > 0 ? "+" : ""}${v.toFixed(2)}%`;

export const fmtChange = (v) =>
  v == null ? "—" : `${v > 0 ? "+" : ""}${v.toFixed(2)}`;

export const fmtTime = (iso) => {
  if (!iso) return "";
  try {
    return new Date(iso).toLocaleString("zh-TW", {
      month: "2-digit",
      day: "2-digit",
      hour: "2-digit",
      minute: "2-digit",
    });
  } catch {
    return iso;
  }
};

// 科技新聞類別色標（架構文件 §2.1）。
export const categoryColor = (cat) =>
  ({
    AI: "bg-violet-500/20 text-violet-300",
    半導體: "bg-cyan-500/20 text-cyan-300",
    雲端: "bg-blue-500/20 text-blue-300",
    資安: "bg-red-500/20 text-red-300",
    軟體: "bg-emerald-500/20 text-emerald-300",
    硬體: "bg-amber-500/20 text-amber-300",
  }[cat] || "bg-neutral-600/30 text-neutral-300");
