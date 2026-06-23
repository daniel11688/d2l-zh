"""組裝單日完整快照並寫入資料庫，等同架構文件 §六 SOP 的
Step 1（搜尋）+ Step 3（歸檔）的自動化版本。
"""
from __future__ import annotations

import logging
from datetime import datetime, timezone

from ..crawler import macro, market, news
from ..database import upsert_report

log = logging.getLogger(__name__)


def _last_trading_day(now: datetime) -> str:
    """週末退回最近交易日（簡化版，未含美國聯邦假日）。"""
    d = now
    while d.weekday() >= 5:  # 5=六, 6=日
        d = d.fromordinal(d.toordinal() - 1)
    return d.strftime("%Y-%m-%d")


def _indices_summary(indices: list[dict]) -> str:
    """產生一句話客觀盤面描述（無投資建議，架構文件 §3.1）。"""
    ups = [i for i in indices if (i.get("change_pct") or 0) > 0]
    downs = [i for i in indices if (i.get("change_pct") or 0) < 0]
    if len(ups) == len(indices):
        return "三大指數同步收紅。"
    if len(downs) == len(indices):
        return "三大指數同步收黑。"
    return f"三大指數漲跌互見（{len(ups)} 漲 {len(downs)} 跌）。"


def build_snapshot(status: str = "published") -> dict:
    now = datetime.now(timezone.utc)
    indices = market.fetch_indices()

    snapshot = {
        "date": _last_trading_day(now),
        "generated_at": now.isoformat(),
        "status": status,
        "indices": indices,
        "indices_summary": _indices_summary(indices),
        "sentiment": market.fetch_sentiment(),
        "macro": macro.fetch_macro(),
        "holdings": market.fetch_etf_holdings(),
        "sectors": market.fetch_sectors(),
        "events": _upcoming_events(),
        "financial_news": news.fetch_financial_news(),
        "tech_news": news.fetch_tech_news(),
    }
    return snapshot


def _upcoming_events() -> list[dict]:
    """本週重要財報與總經日曆（架構文件 §5.3）。目前用示範資料，
    可改接 BEA / BLS / 財報行事曆 API。"""
    from ..crawler import demo_data

    return demo_data.demo_events()


def refresh_report(status: str = "published") -> dict:
    """抓取 + 歸檔，回傳完整快照。對外 API 與 CLI 共用入口。"""
    snapshot = build_snapshot(status=status)
    report = upsert_report(snapshot)
    log.info("已歸檔 %s（金融 %d 則 / 科技 %d 則）",
             report.report_date, report.fin_news_count, report.tech_news_count)
    return report.to_dict()
