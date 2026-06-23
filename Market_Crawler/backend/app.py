"""FastAPI 伺服器。

端點：
  GET  /api/health               健康檢查
  GET  /api/config               目前設定摘要（不含敏感金鑰）
  POST /api/refresh              觸發抓取 + 歸檔（等同說「更新」）
  GET  /api/report/latest        最新一日完整報告
  GET  /api/report/{date}        指定日期報告
  GET  /api/reports              歷史列表（含數值指數欄）
  GET  /api/scheduler/status     排程器狀態（含下次執行時間）
  POST /api/scheduler/trigger    手動立即執行
"""
from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .config import (
    ANTHROPIC_API_KEY,
    FRED_API_KEY,
    LIVE_FETCH,
    SCHEDULE_HOUR,
    SCHEDULE_MINUTE,
)
from .database import Report, SessionLocal, init_db
from .schemas import Report as ReportSchema
from .schemas import ReportSummary, SchedulerStatus
from .services.report_builder import refresh_report
from .services.scheduler import get_status, manual_trigger, start_scheduler, stop_scheduler

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    start_scheduler()
    yield
    stop_scheduler()


app = FastAPI(title="市場科技快報 API", version="2.1", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── 基本 ──────────────────────────────────────────────────────────────────────

@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "service": "market-crawler", "version": "2.1"}


@app.get("/api/config")
def config_summary() -> dict:
    return {
        "live_fetch": LIVE_FETCH,
        "schedule_hour_utc": SCHEDULE_HOUR,
        "schedule_minute_utc": SCHEDULE_MINUTE,
        "schedule_tw": f"{(SCHEDULE_HOUR + 8) % 24:02d}:{SCHEDULE_MINUTE:02d}",
        "fred_api_key_set": bool(FRED_API_KEY),
        "anthropic_api_key_set": bool(ANTHROPIC_API_KEY),
    }


# ── 報告 ──────────────────────────────────────────────────────────────────────

@app.post("/api/refresh", response_model=ReportSchema)
def refresh(status: str = "published") -> dict:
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


# ── 排程器 ────────────────────────────────────────────────────────────────────

@app.get("/api/scheduler/status", response_model=SchedulerStatus)
def scheduler_status() -> dict:
    return get_status()


@app.post("/api/scheduler/trigger", response_model=ReportSchema)
async def scheduler_trigger() -> dict:
    """立即執行排程任務（手動觸發）。"""
    return await manual_trigger()
