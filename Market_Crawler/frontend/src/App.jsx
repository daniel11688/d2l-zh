import { useCallback, useEffect, useState } from "react";
import {
  getLatestReport,
  getReportByDate,
  getSchedulerStatus,
  refreshReport,
} from "./api";
import { ToastProvider, useToast } from "./ToastContext";
import Header from "./components/Header";
import TabBar from "./components/TabBar";
import ReportView from "./components/ReportView";
import ReportSkeleton from "./components/Skeleton";
import HistoryPage from "./components/HistoryPage";
import SettingsPage from "./components/SettingsPage";

function Inner() {
  const toast = useToast();
  const [tab, setTab] = useState("report");

  // 快報狀態
  const [report, setReport] = useState(null);
  const [reportLoading, setReportLoading] = useState(true);
  const [reportError, setReportError] = useState("");
  const [refreshing, setRefreshing] = useState(false);
  const [viewDate, setViewDate] = useState(null); // null = 最新

  // 排程器狀態（用於 Header 顯示）
  const [schedulerStatus, setSchedulerStatus] = useState(null);

  // ── 載入報告 ─────────────────────────────────────────
  const loadReport = useCallback(async (date = null) => {
    setReportLoading(true);
    setReportError("");
    try {
      const data = date ? await getReportByDate(date) : await getLatestReport();
      setReport(data);
    } catch (e) {
      setReportError(e.message);
    } finally {
      setReportLoading(false);
    }
  }, []);

  // ── 初始載入 ─────────────────────────────────────────
  useEffect(() => {
    loadReport(null);
    getSchedulerStatus()
      .then(setSchedulerStatus)
      .catch(() => null);
  }, [loadReport]);

  // ── 手動更新 ─────────────────────────────────────────
  const handleRefresh = async () => {
    setRefreshing(true);
    setViewDate(null); // 切回最新
    try {
      const data = await refreshReport();
      setReport(data);
      getSchedulerStatus().then(setSchedulerStatus).catch(() => null);
      toast("更新完成！", "success");
    } catch (e) {
      toast(e.message, "error");
    } finally {
      setRefreshing(false);
    }
  };

  // ── 從歷史頁跳到某日快報 ─────────────────────────────
  const handleSelectDate = (date) => {
    setViewDate(date);
    setTab("report");
    loadReport(date);
  };

  return (
    <div className="max-w-lg mx-auto min-h-screen bg-terminal font-mono pb-16 relative">

      <Header
        date={report?.date}
        generatedAt={report?.generated_at}
        schedulerRunning={schedulerStatus?.running}
        schedulerNextRun={schedulerStatus?.next_run}
        onRefresh={handleRefresh}
        refreshing={refreshing}
      />

      {/* 歷史日期提示條 */}
      {viewDate && tab === "report" && (
        <div className="flex items-center justify-between px-4 py-2 bg-accent/10 border-b border-accent/20 text-xs">
          <span className="text-accent font-mono">查看歷史：{viewDate}</span>
          <button
            onClick={() => { setViewDate(null); loadReport(null); }}
            className="text-neutral-400 hover:text-white ml-2"
          >
            ✕ 回最新
          </button>
        </div>
      )}

      {/* ── 快報頁 ────────────────────────────── */}
      {tab === "report" && (
        <>
          {reportLoading && <ReportSkeleton />}
          {reportError && !reportLoading && (
            <div className="m-4 p-3 rounded-xl border border-down/30 bg-down/5 text-down text-xs">
              {reportError}
              <button onClick={() => loadReport(viewDate)} className="ml-2 underline">重試</button>
            </div>
          )}
          {report && !reportLoading && <ReportView report={report} />}
        </>
      )}

      {/* ── 歷史頁 ────────────────────────────── */}
      {tab === "history" && (
        <HistoryPage onSelectDate={handleSelectDate} />
      )}

      {/* ── 設定頁 ────────────────────────────── */}
      {tab === "settings" && (
        <SettingsPage />
      )}

      <TabBar active={tab} onChange={setTab} />
    </div>
  );
}

export default function App() {
  return (
    <ToastProvider>
      <Inner />
    </ToastProvider>
  );
}
