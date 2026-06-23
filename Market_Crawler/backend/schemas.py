"""API 回應的 Pydantic 結構，對應架構文件 §2.1 的版面區塊。"""
from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel


class IndexItem(BaseModel):
    key: str
    name: str
    close: Optional[float] = None
    change: Optional[float] = None
    change_pct: Optional[float] = None


class MacroItem(BaseModel):
    key: str
    name: str
    value: str
    note: str = ""
    as_of: str = ""


class Holding(BaseModel):
    symbol: str
    name: str
    close: Optional[float] = None
    change: Optional[float] = None
    change_pct: Optional[float] = None
    note: str = ""
    as_of: str = ""
    reliable: bool = True  # 共同基金 NAV 時效落差時標 False（架構文件 §4）


class Sector(BaseModel):
    key: str
    name: str
    change_pct: Optional[float] = None


class Event(BaseModel):
    date: str
    desc: str


class NewsItem(BaseModel):
    title: str
    summary: str = ""
    source: str = ""
    category: str = ""  # 科技新聞用：AI / 半導體 / 軟體 ...
    time: str = ""
    url: str = ""


class Report(BaseModel):
    date: str
    generated_at: Optional[str] = None
    status: str = "published"
    indices: List[IndexItem] = []
    indices_summary: str = ""
    sentiment: List[IndexItem] = []
    macro: List[MacroItem] = []
    holdings: List[Holding] = []
    sectors: List[Sector] = []
    events: List[Event] = []
    financial_news: List[NewsItem] = []
    tech_news: List[NewsItem] = []


class ReportSummary(BaseModel):
    date: str
    status: str
    dow_close: Optional[float] = None
    dow_pct: Optional[float] = None
    sp500_close: Optional[float] = None
    sp500_pct: Optional[float] = None
    nasdaq_close: Optional[float] = None
    nasdaq_pct: Optional[float] = None
    fin_news_count: int = 0
    tech_news_count: int = 0


class SchedulerLastRun(BaseModel):
    triggered_at: Optional[str] = None
    trigger_type: Optional[str] = None
    status: Optional[str] = None
    report_date: Optional[str] = None
    error_msg: Optional[str] = None


class SchedulerStatus(BaseModel):
    running: bool
    schedule_utc: str
    schedule_tw: str
    next_run: Optional[str] = None
    last_run: Optional[SchedulerLastRun] = None
