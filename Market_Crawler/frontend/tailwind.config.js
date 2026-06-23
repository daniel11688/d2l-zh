/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        // 終端機風格配色（架構文件 §2.1：黑底白字、漲綠跌紅）。
        up: "#22c55e",
        down: "#ef4444",
        terminal: "#0a0a0a",
        panel: "#141414",
        line: "#262626",
      },
      fontFamily: {
        mono: ["ui-monospace", "SFMono-Regular", "Menlo", "Consolas", "monospace"],
      },
    },
  },
  plugins: [],
};
