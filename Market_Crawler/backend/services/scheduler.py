"""APScheduler 整合。每日自動執行市場資料抓取與歸檔。

設計：
- AsyncIOScheduler 與 FastAPI 事件迴圈共用，避免執行緒衝突。
- refresh_report 為同步函式，以 run_in_executor 在執行緒池中執行，
  不阻塞 uvicorn 的 async event loop。
- 執行結果寫入 SchedulerLog 資料表，重啟後仍可查詢歷史狀態。
- 提供 get_status() 供 /api/scheduler/status 端點呼叫。
"""
from __future__ import annotations

import asyncio
import logging
from datetime import datetime, timezone

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger

from ..config import SCHEDULE_HOUR, SCHEDULE_MINUTE
from ..database import get_last_scheduler_log, init_db, log_scheduler_run
from .report_builder import refresh_report

log = logging.getLogger(__name__)

scheduler = AsyncIOScheduler(timezone="UTC")


async def _run_refresh(trigger_type: str = "scheduled") -> dict:
    """在執行緒池中執行同步的 refresh_report，不阻塞 event loop。"""
    triggered_at = datetime.now(timezone.utc)
    loop = asyncio.get_running_loop()
    try:
        snapshot = await loop.run_in_executor(None, refresh_report)
        log_scheduler_run(
            triggered_at=triggered_at,
            status="success",
            trigger_type=trigger_type,
            report_date=snapshot.get("date"),
        )
        log.info("[排程] 更新成功：%s", snapshot.get("date"))
        return snapshot
    except Exception as exc:
        log_scheduler_run(
            triggered_at=triggered_at,
            status="error",
            trigger_type=trigger_type,
            error_msg=str(exc),
        )
        log.error("[排程] 更新失敗：%s", exc)
        raise


async def _scheduled_job() -> None:
    await _run_refresh(trigger_type="scheduled")


async def manual_trigger() -> dict:
    """手動觸發（來自 /api/scheduler/trigger），回傳完整快照。"""
    return await _run_refresh(trigger_type="manual")


def start_scheduler() -> None:
    init_db()
    scheduler.add_job(
        _scheduled_job,
        CronTrigger(hour=SCHEDULE_HOUR, minute=SCHEDULE_MINUTE, timezone="UTC"),
        id="daily_refresh",
        replace_existing=True,
    )
    scheduler.start()
    log.info(
        "[排程] 啟動，每日 %02d:%02d UTC 執行（台灣時間 %02d:%02d）",
        SCHEDULE_HOUR,
        SCHEDULE_MINUTE,
        (SCHEDULE_HOUR + 8) % 24,
        SCHEDULE_MINUTE,
    )


def stop_scheduler() -> None:
    if scheduler.running:
        scheduler.shutdown(wait=False)


def get_status() -> dict:
    job = scheduler.get_job("daily_refresh")
    next_run = job.next_run_time.isoformat() if job and job.next_run_time else None
    last_log = get_last_scheduler_log()

    return {
        "running": scheduler.running,
        "schedule_utc": f"{SCHEDULE_HOUR:02d}:{SCHEDULE_MINUTE:02d}",
        "schedule_tw": f"{(SCHEDULE_HOUR + 8) % 24:02d}:{SCHEDULE_MINUTE:02d}",
        "next_run": next_run,
        "last_run": last_log,
    }
