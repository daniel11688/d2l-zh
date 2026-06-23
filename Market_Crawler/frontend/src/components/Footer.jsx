// 免責聲明（架構文件 §2.1 + §3.2：嚴禁投資建議）。
export default function Footer() {
  return (
    <footer className="px-4 py-6 text-center">
      <p className="text-[10px] text-neutral-600 leading-relaxed">
        本快報僅彙整已公開之客觀市場數據與新聞事實，不構成任何投資建議、預測或推薦。
        <br />
        數據來源各有時效，共同基金 NAV 以標示截止日為準。投資決策請自行評估風險。
      </p>
    </footer>
  );
}
