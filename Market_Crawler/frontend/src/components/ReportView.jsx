import IndicesSection from "./IndicesSection";
import MacroSection from "./MacroSection";
import HoldingsSection from "./HoldingsSection";
import SectorsSection from "./SectorsSection";
import EventsSection from "./EventsSection";
import NewsSection from "./NewsSection";
import Footer from "./Footer";

// 完整報告檢視（快報 tab 的主體內容）。
export default function ReportView({ report }) {
  return (
    <main className="animate-fade-in">
      <IndicesSection indices={report.indices} summary={report.indices_summary} />
      <MacroSection macro={report.macro} sentiment={report.sentiment} />
      <HoldingsSection holdings={report.holdings} />
      <SectorsSection sectors={report.sectors} />
      <EventsSection events={report.events} />
      <NewsSection title="金融新聞" items={report.financial_news} />
      <NewsSection title="科技新聞" items={report.tech_news} showCategory />
      <Footer />
    </main>
  );
}
