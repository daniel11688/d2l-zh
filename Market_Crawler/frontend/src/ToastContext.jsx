import { createContext, useCallback, useContext, useState } from "react";

const Ctx = createContext(null);

let _id = 0;

export function ToastProvider({ children }) {
  const [toasts, setToasts] = useState([]);

  const add = useCallback((message, type = "info") => {
    const id = ++_id;
    setToasts(t => [...t, { id, message, type }]);
    setTimeout(() => setToasts(t => t.filter(x => x.id !== id)), 4000);
  }, []);

  const dismiss = useCallback((id) => setToasts(t => t.filter(x => x.id !== id)), []);

  return (
    <Ctx.Provider value={add}>
      {children}
      {/* Toast container – fixed top-centre */}
      <div className="fixed top-4 left-0 right-0 z-50 flex flex-col items-center gap-2 pointer-events-none px-4">
        {toasts.map(t => (
          <div
            key={t.id}
            onClick={() => dismiss(t.id)}
            className={`
              animate-slide-up pointer-events-auto max-w-sm w-full
              rounded-xl px-4 py-3 text-sm font-mono shadow-xl cursor-pointer
              border flex items-start gap-2
              ${t.type === "success"
                ? "bg-up/10 border-up/30 text-up"
                : t.type === "error"
                ? "bg-down/10 border-down/30 text-down"
                : "bg-panel border-line text-neutral-300"}
            `}
          >
            <span className="shrink-0 mt-px">
              {t.type === "success" ? "✓" : t.type === "error" ? "✕" : "ℹ"}
            </span>
            <span className="leading-snug">{t.message}</span>
          </div>
        ))}
      </div>
    </Ctx.Provider>
  );
}

export const useToast = () => useContext(Ctx);
