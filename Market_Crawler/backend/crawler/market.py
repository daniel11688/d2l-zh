"""指數、市場情緒指標、ETF 持股、類股表現 —— 透過 yfinance 抓取。

設計原則（對應架構文件 §四「手機 sandbox 封鎖 fetch」的根本解法）：
抓取移到後端伺服器執行，前端只讀靜態 JSON，因此不受瀏覽器 sandbox 限制。
任何一項抓取失敗都會退回示範資料，確保輸出永遠完整。
"""
from __future__ import annotations

import logging

from ..config import (
    ETF_HOLDINGS,
    INDEX_TICKERS,
    LIVE_FETCH,
    SECTOR_TICKERS,
    SENTIMENT_TICKERS,
)
from . import demo_data

log = logging.getLogger(__name__)


def _quote(ticker: str) -> dict | None:
    """回傳單一標的的 {close, change, change_pct}，失敗回 None。"""
    try:
        import yfinance as yf  # 延遲匯入：未安裝時不影響示範模式
    except ImportError:
        log.warning("yfinance 未安裝，無法實際抓取 %s", ticker)
        return None

    try:
        hist = yf.Ticker(ticker).history(period="5d")
        if hist.empty or len(hist) < 2:
            return None
        close = float(hist["Close"].iloc[-1])
        prev = float(hist["Close"].iloc[-2])
        change = close - prev
        change_pct = (change / prev * 100) if prev else 0.0
        return {
            "close": round(close, 2),
            "change": round(change, 2),
            "change_pct": round(change_pct, 2),
        }
    except Exception as exc:  # 網路 / 解析錯誤都退回示範資料
        log.warning("抓取 %s 失敗：%s", ticker, exc)
        return None


def fetch_indices() -> list[dict]:
    if not LIVE_FETCH:
        return demo_data.demo_indices()
    out: list[dict] = []
    for key, (ticker, name) in INDEX_TICKERS.items():
        q = _quote(ticker)
        if q is None:
            return demo_data.demo_indices()
        out.append({"key": key, "name": name, **q})
    return out


def fetch_sentiment() -> list[dict]:
    if not LIVE_FETCH:
        return demo_data.demo_sentiment()
    out: list[dict] = []
    for key, (ticker, name) in SENTIMENT_TICKERS.items():
        q = _quote(ticker)
        if q is None:
            return demo_data.demo_sentiment()
        out.append({"key": key, "name": name, **q})
    return out


def fetch_etf_holdings() -> list[dict]:
    if not LIVE_FETCH:
        return demo_data.demo_holdings()
    out: list[dict] = []
    for symbol, name, note in ETF_HOLDINGS:
        q = _quote(symbol)
        if q is None:
            return demo_data.demo_holdings()
        out.append({"symbol": symbol, "name": name, "note": note, "reliable": True, **q})
    # 共同基金 NAV 不在 yfinance 可靠範圍內，沿用示範資料中的基金列（標 reliable=False）
    out.extend([h for h in demo_data.demo_holdings() if not h.get("reliable", True)])
    return out


def fetch_sectors() -> list[dict]:
    if not LIVE_FETCH:
        return demo_data.demo_sectors()
    out: list[dict] = []
    for ticker, name in SECTOR_TICKERS.items():
        q = _quote(ticker)
        if q is None:
            return demo_data.demo_sectors()
        out.append({"key": ticker, "name": name, "change_pct": q["change_pct"]})
    return out
