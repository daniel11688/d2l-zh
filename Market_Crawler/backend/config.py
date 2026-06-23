"""集中設定。所有外部依賴（API key、網路抓取開關）都可由環境變數覆寫，
未設定時系統會退回示範資料，確保開箱即用。"""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = os.getenv("MC_DB_PATH", str(BASE_DIR / "market.db"))
DATABASE_URL = f"sqlite:///{DB_PATH}"

# 抓取開關：設為 "1" 時嘗試實際連線（yfinance / RSS / FRED）。
# 預設關閉，避免在無外網或無金鑰環境下失敗，改用示範資料。
LIVE_FETCH = os.getenv("MC_LIVE_FETCH", "0") == "1"

# 各資料源金鑰（選用）。
FRED_API_KEY = os.getenv("FRED_API_KEY", "")

# 翻譯／摘要用的 Claude API（選用）。未設定時新聞保留原文。
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
ANTHROPIC_MODEL = os.getenv("MC_ANTHROPIC_MODEL", "claude-opus-4-8")

# 追蹤標的設定（對應架構文件 §3.1）。
INDEX_TICKERS = {
    "dow": ("^DJI", "道瓊工業指數"),
    "sp500": ("^GSPC", "標普500指數"),
    "nasdaq": ("^IXIC", "那斯達克綜合指數"),
}

# 市場情緒指標（架構文件 §5.1 Priority 1 補強）。
SENTIMENT_TICKERS = {
    "vix": ("^VIX", "VIX 恐慌指數"),
    "wti": ("CL=F", "WTI 原油"),
    "usdtwd": ("TWD=X", "USD/TWD 匯率"),
}

# 持股 / ETF 追蹤（架構文件 §3.1）。
ETF_HOLDINGS = [
    ("VOO", "Vanguard S&P 500 ETF", ""),
    ("QQQ", "Invesco QQQ Trust", ""),
    ("SMH", "VanEck Semiconductor ETF", "建議固定追蹤"),
]

# 類股表現（架構文件 §5.6 Priority 3 補強）。
SECTOR_TICKERS = {
    "XLK": "科技",
    "SMH": "半導體",
    "XLE": "能源",
    "XLF": "金融",
    "XLV": "醫療",
}

# 新聞 RSS 來源。財經與科技分流。
FINANCIAL_RSS = [
    "https://feeds.a.dj.com/rss/RSSMarketsMain.xml",
    "https://www.cnbc.com/id/10000664/device/rss/rss.html",
]
TECH_RSS = [
    "https://feeds.arstechnica.com/arstechnica/technology-lab",
    "https://www.theverge.com/rss/index.xml",
]
NEWS_LOOKBACK_HOURS = 48
NEWS_MIN, NEWS_MAX = 3, 8

# 排程設定：每日自動更新時間（UTC）。
# 22:30 UTC = 台灣時間隔日 06:30，美股收盤後約 6 小時。
SCHEDULE_HOUR = int(os.getenv("MC_SCHEDULE_HOUR", "22"))
SCHEDULE_MINUTE = int(os.getenv("MC_SCHEDULE_MINUTE", "30"))
