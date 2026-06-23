import { useEffect, useState, useCallback } from "react";
import { getLatestReport, refreshReport } from "./api";
import Header from "./components/Header";
import IndicesSection from "./components/IndicesSection";
import MacroSection from "./components/MacroSection";
import HoldingsSection from "./components/HoldingsSection";
import SectorsSection from "./components/SectorsSection";
import EventsSection from "./components/EventsSection";
import NewsSection from "./components/NewsSection";
import Footer from "./components/Footer";

// 看板主頁。版面由上至下對應架構文件 §2.1 的版面結構。
export default function App() {
  const [report, setReport] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const load = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      setReport(await getLatestReport());
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    load();
  }, [load]);

  // 「更新」：觸發後端抓取 + 歸檔，再載入結果（架構文件 §六 SOP）。
  const handleRefresh = async () => {
    setRefreshing(true);
    setError("");
    try {
      setReport(await refreshReport());
    } catch (e) {
      setError(e.message);
    } finally {
      setRefreshing(false);
    }
  };

  return (
    <div className="max-w-lg mx-auto min-h-screen bg-terminal font-mono">
      <Header
        date={report?.date}
        generatedAt={report?.generated_at}
        status={report?.status}
        onRefresh={handleRefresh}
        refreshing={refreshing}
      />

      {loading && (
        <div className="p-8 text-center text-neutral-500 text-sm">載入中…</div>
      )}

      {error && (
        <div className="m-4 p-3 rounded border border-down/40 bg-down/10 text-down text-xs">
          {error}
          <button onClick={load} className="ml-2 underline">
            重試
          </button>
        </div>
      )}

      {report && !loading && (
        <main>
          <IndicesSection indices={report.indices} summary={report.indices_summary} />
          <MacroSection macro={report.macro} sentiment={report.sentiment} />
          <HoldingsSection holdings={report.holdings} />
          <SectorsSection sectors={report.sectors} />
          <EventsSection events={report.events} />
          <NewsSection title="金融新聞" items={report.financial_news} />
          <NewsSection title="科技新聞" items={report.tech_news} showCategory />
          <Footer />
        </main>
      )}
    </div>
  );
}
