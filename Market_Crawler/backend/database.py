"""SQLite 資料層，取代原架構的 Notion Database（歷史歸檔）。

每日一筆 Report，並把可查詢的指數欄位拆成數值欄（對應架構文件 §5.4
Priority 2：指數欄位改數字型態，方便排序與畫趨勢圖），完整快照存於 data_json。
"""
from __future__ import annotations

import json
from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    Integer,
    String,
    Text,
    create_engine,
)
from sqlalchemy.orm import declarative_base, sessionmaker

from .config import DATABASE_URL

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()


class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True)
    report_date = Column(String(10), unique=True, index=True, nullable=False)  # YYYY-MM-DD
    generated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    status = Column(String(16), default="published")  # 已發布 / 草稿

    # 數值型指數欄（可排序、可畫圖）。
    dow_close = Column(Float)
    dow_pct = Column(Float)
    sp500_close = Column(Float)
    sp500_pct = Column(Float)
    nasdaq_close = Column(Float)
    nasdaq_pct = Column(Float)

    fin_news_count = Column(Integer, default=0)
    tech_news_count = Column(Integer, default=0)

    # 完整快照（indices / macro / holdings / sectors / events / news）。
    data_json = Column(Text, nullable=False)

    def to_dict(self) -> dict:
        data = json.loads(self.data_json)
        data["status"] = self.status
        data["generated_at"] = (
            self.generated_at.isoformat() if self.generated_at else None
        )
        return data

    def summary_row(self) -> dict:
        """歷史列表用的精簡資料。"""
        return {
            "date": self.report_date,
            "status": self.status,
            "dow_close": self.dow_close,
            "dow_pct": self.dow_pct,
            "sp500_close": self.sp500_close,
            "sp500_pct": self.sp500_pct,
            "nasdaq_close": self.nasdaq_close,
            "nasdaq_pct": self.nasdaq_pct,
            "fin_news_count": self.fin_news_count,
            "tech_news_count": self.tech_news_count,
        }


class SchedulerLog(Base):
    """排程執行紀錄：重啟後仍可查詢歷史執行狀態。"""

    __tablename__ = "scheduler_logs"

    id = Column(Integer, primary_key=True)
    triggered_at = Column(DateTime, nullable=False)
    trigger_type = Column(String(16), default="scheduled")  # scheduled / manual
    status = Column(String(16), nullable=False)             # success / error
    report_date = Column(String(10), nullable=True)
    error_msg = Column(Text, nullable=True)

    def to_dict(self) -> dict:
        return {
            "triggered_at": self.triggered_at.isoformat() if self.triggered_at else None,
            "trigger_type": self.trigger_type,
            "status": self.status,
            "report_date": self.report_date,
            "error_msg": self.error_msg,
        }


def init_db() -> None:
    Base.metadata.create_all(engine)


def log_scheduler_run(
    triggered_at: datetime,
    status: str,
    trigger_type: str = "scheduled",
    report_date: str | None = None,
    error_msg: str | None = None,
) -> None:
    init_db()
    with SessionLocal() as session:
        entry = SchedulerLog(
            triggered_at=triggered_at,
            trigger_type=trigger_type,
            status=status,
            report_date=report_date,
            error_msg=error_msg,
        )
        session.add(entry)
        session.commit()


def get_last_scheduler_log() -> dict | None:
    with SessionLocal() as session:
        entry = (
            session.query(SchedulerLog)
            .order_by(SchedulerLog.triggered_at.desc())
            .first()
        )
        return entry.to_dict() if entry else None


def _index_pct(snapshot: dict, key: str) -> tuple[float | None, float | None]:
    for item in snapshot.get("indices", []):
        if item.get("key") == key:
            return item.get("close"), item.get("change_pct")
    return None, None


def upsert_report(snapshot: dict) -> Report:
    """以日期為主鍵寫入 / 覆寫當日報告，回傳 Report。"""
    init_db()
    date = snapshot["date"]
    dow_close, dow_pct = _index_pct(snapshot, "dow")
    sp_close, sp_pct = _index_pct(snapshot, "sp500")
    nq_close, nq_pct = _index_pct(snapshot, "nasdaq")

    with SessionLocal() as session:
        report = (
            session.query(Report).filter(Report.report_date == date).one_or_none()
        )
        if report is None:
            report = Report(report_date=date)
            session.add(report)

        report.generated_at = datetime.now(timezone.utc)
        report.status = snapshot.get("status", "published")
        report.dow_close, report.dow_pct = dow_close, dow_pct
        report.sp500_close, report.sp500_pct = sp_close, sp_pct
        report.nasdaq_close, report.nasdaq_pct = nq_close, nq_pct
        report.fin_news_count = len(snapshot.get("financial_news", []))
        report.tech_news_count = len(snapshot.get("tech_news", []))
        report.data_json = json.dumps(snapshot, ensure_ascii=False)

        session.commit()
        session.refresh(report)
        # detach 後仍可用：先取出需要的資料
        session.expunge(report)
        return report
