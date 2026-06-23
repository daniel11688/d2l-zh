import { useEffect, useState } from "react";

// 倒計時 hook：每分鐘重算，回傳「Xh Ym 後」字串。
export function useCountdown(targetIso) {
  const [text, setText] = useState("");

  useEffect(() => {
    if (!targetIso) { setText(""); return; }
    const compute = () => {
      const diff = new Date(targetIso) - Date.now();
      if (diff <= 0) { setText("即將更新"); return; }
      const h = Math.floor(diff / 3600000);
      const m = Math.floor((diff % 3600000) / 60000);
      setText(h > 0 ? `${h}h ${m}m 後更新` : `${m}m 後更新`);
    };
    compute();
    const id = setInterval(compute, 60_000);
    return () => clearInterval(id);
  }, [targetIso]);

  return text;
}
