"""示範資料集。當 LIVE_FETCH 關閉或實際抓取失敗時使用，
讓整套系統在無外網 / 無金鑰的環境也能完整 demo（對應架構文件的靜態內嵌精神）。"""
from __future__ import annotations


def demo_indices() -> list[dict]:
    return [
        {"key": "dow", "name": "道瓊工業指數", "close": 51564.70, "change": 72.10, "change_pct": 0.14},
        {"key": "sp500", "name": "標普500指數", "close": 7500.58, "change": 80.20, "change_pct": 1.08},
        {"key": "nasdaq", "name": "那斯達克綜合指數", "close": 26517.93, "change": 497.30, "change_pct": 1.91},
    ]


def demo_sentiment() -> list[dict]:
    return [
        {"key": "vix", "name": "VIX 恐慌指數", "close": 14.20, "change": -0.80, "change_pct": -5.33},
        {"key": "wti", "name": "WTI 原油", "close": 72.45, "change": 0.55, "change_pct": 0.77},
        {"key": "usdtwd", "name": "USD/TWD 匯率", "close": 32.18, "change": -0.04, "change_pct": -0.12},
    ]


def demo_macro() -> list[dict]:
    return [
        {"key": "cpi", "name": "CPI 年增率", "value": "3.1%", "note": "BLS 官方", "as_of": "2026-05"},
        {"key": "core_cpi", "name": "核心 CPI 年增率", "value": "3.4%", "note": "BLS 官方", "as_of": "2026-05"},
        {"key": "us10y", "name": "10年期公債殖利率", "value": "4.28%", "note": "FRED", "as_of": "2026-06-23"},
        {"key": "fed_funds", "name": "聯邦基金利率", "value": "4.25–4.50%", "note": "FOMC", "as_of": "2026-06-18"},
    ]


def demo_holdings() -> list[dict]:
    return [
        {"symbol": "VOO", "name": "Vanguard S&P 500 ETF", "close": 690.12, "change": 7.30, "change_pct": 1.07, "note": "", "reliable": True},
        {"symbol": "QQQ", "name": "Invesco QQQ Trust", "close": 642.88, "change": 11.90, "change_pct": 1.88, "note": "", "reliable": True},
        {"symbol": "SMH", "name": "VanEck Semiconductor ETF", "close": 358.41, "change": 19.20, "change_pct": 5.66, "note": "建議固定追蹤", "reliable": True},
        {"symbol": "LU0109392836", "name": "富蘭克林科技基金 A(acc) USD", "close": 78.40, "change": 1.10, "change_pct": 1.42, "note": "⚠️ 份額別易混淆，需確認", "as_of": "2026-06-20", "reliable": False},
        {"symbol": "LU0098860793", "name": "富蘭克林穩定月收益 A(Mdis) USD", "close": 9.98, "change": 0.01, "change_pct": 0.10, "note": "盧森堡官網 NAV", "as_of": "2026-06-20", "reliable": True},
        {"symbol": "TFEQX", "name": "法人機構-國際股票 Primary", "close": None, "change": None, "change_pct": None, "note": "❌ 各來源分歧，日期不確定", "reliable": False},
    ]


def demo_sectors() -> list[dict]:
    return [
        {"key": "XLK", "name": "科技", "change_pct": 2.1},
        {"key": "SMH", "name": "半導體", "change_pct": 5.7},
        {"key": "XLE", "name": "能源", "change_pct": -0.5},
        {"key": "XLF", "name": "金融", "change_pct": 0.3},
        {"key": "XLV", "name": "醫療", "change_pct": -1.2},
    ]


def demo_events() -> list[dict]:
    return [
        {"date": "6/24", "desc": "Micron (MU) Q3 財報"},
        {"date": "6/25", "desc": "5月 PCE 物價指數（BEA）"},
        {"date": "6/25", "desc": "Q1 GDP 最終估值（BEA）"},
        {"date": "6/28", "desc": "5月 消費者信心指數"},
    ]


def demo_financial_news() -> list[dict]:
    return [
        {"title": "聯準會官員重申通膨回落前不急於降息", "summary": "多位 FOMC 票委於公開談話中表示，需更多數據確認通膨穩定回到 2% 目標後才會考慮調整政策。", "source": "Reuters", "time": "2026-06-23T13:40:00Z", "url": "https://www.reuters.com/markets/"},
        {"title": "5月零售銷售月增 0.4% 優於市場預期", "summary": "美國商務部公布之數據顯示消費動能維持穩健，核心零售亦同步上揚。", "source": "CNBC", "time": "2026-06-23T12:10:00Z", "url": "https://www.cnbc.com/markets/"},
        {"title": "10年期公債殖利率回落至 4.28%", "summary": "降息預期升溫帶動美債買盤，長天期殖利率走低。", "source": "Bloomberg", "time": "2026-06-23T11:05:00Z", "url": "https://www.bloomberg.com/markets"},
    ]


def demo_tech_news() -> list[dict]:
    return [
        {"title": "輝達發表新一代資料中心 GPU，強調能效提升", "summary": "新架構主打單位功耗推論效能成長，鎖定大型語言模型部署需求。", "source": "Ars Technica", "category": "半導體", "time": "2026-06-23T14:20:00Z", "url": "https://arstechnica.com/"},
        {"title": "主要雲端業者調降 AI 推論服務價格", "summary": "競爭加劇下，多家雲端供應商下修每百萬 token 計價，降低企業導入門檻。", "source": "The Verge", "category": "雲端", "time": "2026-06-23T10:30:00Z", "url": "https://www.theverge.com/"},
        {"title": "開源大型語言模型釋出新版本，擴大上下文視窗", "summary": "新版本將可處理之上下文長度顯著提升，並改善多語言表現。", "source": "Ars Technica", "category": "AI", "time": "2026-06-23T09:15:00Z", "url": "https://arstechnica.com/"},
    ]
