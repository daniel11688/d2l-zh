"""總體經濟數據（CPI / 核心CPI / 10年期殖利率 / 聯邦基金利率）。

優先使用 FRED API（需 FRED_API_KEY），無金鑰或抓取失敗則退回示範資料。
CPI 為月頻資料（架構文件 §3.1），其餘為日頻 / FOMC 頻率。
"""
from __future__ import annotations

import logging

from ..config import FRED_API_KEY, LIVE_FETCH
from . import demo_data

log = logging.getLogger(__name__)

# FRED series id 對應。
FRED_SERIES = {
    "cpi": ("CPIAUCSL", "CPI 年增率", True),       # 需轉年增率
    "core_cpi": ("CPILFESL", "核心 CPI 年增率", True),
    "us10y": ("DGS10", "10年期公債殖利率", False),
    "fed_funds": ("FEDFUNDS", "聯邦基金利率", False),
}


def _fred_latest(series_id: str) -> tuple[float, str] | None:
    try:
        import requests
    except ImportError:
        return None
    url = "https://api.stlouisfed.org/fred/series/observations"
    params = {
        "series_id": series_id,
        "api_key": FRED_API_KEY,
        "file_type": "json",
        "sort_order": "desc",
        "limit": 13,  # 取近 13 期以便算 CPI 年增率
    }
    try:
        resp = requests.get(url, params=params, timeout=15)
        resp.raise_for_status()
        obs = [o for o in resp.json().get("observations", []) if o["value"] != "."]
        if not obs:
            return None
        return float(obs[0]["value"]), obs[0]["date"]
    except Exception as exc:
        log.warning("FRED 抓取 %s 失敗：%s", series_id, exc)
        return None


def _fred_yoy(series_id: str) -> tuple[float, str] | None:
    """以 13 期資料計算年增率（最新 vs 12 個月前）。"""
    try:
        import requests
    except ImportError:
        return None
    url = "https://api.stlouisfed.org/fred/series/observations"
    params = {
        "series_id": series_id,
        "api_key": FRED_API_KEY,
        "file_type": "json",
        "sort_order": "desc",
        "limit": 13,
    }
    try:
        resp = requests.get(url, params=params, timeout=15)
        resp.raise_for_status()
        obs = [o for o in resp.json().get("observations", []) if o["value"] != "."]
        if len(obs) < 13:
            return None
        latest, year_ago = float(obs[0]["value"]), float(obs[12]["value"])
        yoy = (latest / year_ago - 1) * 100
        return round(yoy, 1), obs[0]["date"][:7]
    except Exception as exc:
        log.warning("FRED 年增率 %s 失敗：%s", series_id, exc)
        return None


def fetch_macro() -> list[dict]:
    if not LIVE_FETCH or not FRED_API_KEY:
        return demo_data.demo_macro()

    out: list[dict] = []
    for key, (series_id, name, is_yoy) in FRED_SERIES.items():
        result = _fred_yoy(series_id) if is_yoy else _fred_latest(series_id)
        if result is None:
            return demo_data.demo_macro()
        value, as_of = result
        out.append(
            {
                "key": key,
                "name": name,
                "value": f"{value}%",
                "note": "FRED",
                "as_of": as_of,
            }
        )
    return out
