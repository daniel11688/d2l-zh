"""FastAPI 伺服器：取代架構文件中「Claude 手動三步驟」的後端 API。

端點：
  GET  /api/health            健康檢查
  POST /api/refresh           觸發抓取 + 歸檔（等同說「更新」）
  GET  /api/report/latest     取得最新一日完整報告（前端看板用）
  GET  /api/report/{date}     取得指定日期報告
  GET  /api/reports           歷史列表（含可排序的數值指數欄）
"""
from __future__ import annotations

import logging

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .database import Report, SessionLocal, init_db
from .schemas import Report as ReportSchema
from .schemas import ReportSummary
from .services.report_builder import refresh_report

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="市場科技快報 API", version="2.0")

# 前端為獨立 Vite 服務，開放跨來源讀取。
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def _startup() -> None:
    init_db()


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "service": "market-crawler"}


@app.post("/api/refresh", response_model=ReportSchema)
def refresh(status: str = "published") -> dict:
    """抓取最新市場資料、寫入資料庫並回傳。"""
    return refresh_report(status=status)


@app.get("/api/report/latest", response_model=ReportSchema)
def latest_report() -> dict:
    with SessionLocal() as session:
        report = (
            session.query(Report).order_by(Report.report_date.desc()).first()
        )
        if report is None:
            raise HTTPException(404, "尚無報告，請先呼叫 POST /api/refresh")
        return report.to_dict()


@app.get("/api/report/{date}", response_model=ReportSchema)
def report_by_date(date: str) -> dict:
    with SessionLocal() as session:
        report = (
            session.query(Report).filter(Report.report_date == date).one_or_none()
        )
        if report is None:
            raise HTTPException(404, f"找不到 {date} 的報告")
        return report.to_dict()


@app.get("/api/reports", response_model=list[ReportSummary])
def list_reports(limit: int = 30) -> list[dict]:
    with SessionLocal() as session:
        rows = (
            session.query(Report)
            .order_by(Report.report_date.desc())
            .limit(limit)
            .all()
        )
        return [r.summary_row() for r in rows]
