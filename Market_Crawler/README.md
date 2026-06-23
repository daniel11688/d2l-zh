# 市場科技快報 · Market Crawler

個人化美國金融與科技市場資訊彙整系統。這是
[`系統架構文件`](docs/architecture.md) 所述 Claude 手動驅動方案的**自動化後端版本**：
把資料抓取從瀏覽器移到伺服器端，徹底解決原方案「手機 sandbox 封鎖 `fetch()`」的限制。

```
排程 / 手動觸發
      ↓
後端 Crawler（指數 / 總經 / ETF / 類股 / 新聞）
      ↓
SQLite 歷史歸檔（取代 Notion Database）
      ↓
FastAPI  ──/api──▶  React 看板（終端機風格，手機優化）
```

## 架構對照

| 原架構（手動） | 本實作（自動化） |
|---|---|
| Claude `web_search` 手動搜尋 | 後端 Crawler 模組（`backend/crawler/`） |
| `str_replace` 更新靜態 JSX | React 看板讀 `/api/report/latest` |
| Notion Database 歸檔 | SQLite `reports` 表（數值欄可排序畫圖） |
| `present_files` 呈現 Artifact | Vite 開發伺服器 / 靜態部署 |
| 手機 sandbox 無法 fetch | 抓取在伺服器端，前端只讀 JSON ✅ |

## 功能對應架構文件補強建議

- ✅ §5.1 市場情緒指標：VIX / WTI 原油 / USD-TWD
- ✅ §5.2 新聞原文連結：每則新聞保留 `url`
- ✅ §5.3 本週財報與總經日曆：`events` 區塊
- ✅ §5.4 指數欄位數字型態：`reports` 表 `*_close` / `*_pct` 為 `Float`
- ✅ §5.6 類股表現摘要：XLK / SMH / XLE / XLF / XLV 橫條圖

## 快速開始

### 後端

```bash
cd backend
pip install -r requirements.txt

# 抓取一次並寫入資料庫（等同說「更新」）。預設使用示範資料。
python -m backend.refresh        # 從 Market_Crawler/ 目錄執行

# 啟動 API 伺服器
uvicorn backend.app:app --reload --port 8000
```

> 預設 `MC_LIVE_FETCH=0` 使用內建示範資料，**無需外網或金鑰即可完整運行**。
> 要實際抓取，複製 `.env.example` 為 `.env`，設定 `MC_LIVE_FETCH=1`
> 並（選用）填入 `FRED_API_KEY`、`ANTHROPIC_API_KEY`。

### 前端

```bash
cd frontend
npm install
npm run dev        # http://localhost:5173，/api 自動代理到 :8000
```

## API 端點

| 方法 | 路徑 | 說明 |
|---|---|---|
| `GET` | `/api/health` | 健康檢查 |
| `POST` | `/api/refresh` | 觸發抓取 + 歸檔，回傳當日報告 |
| `GET` | `/api/report/latest` | 最新一日完整報告 |
| `GET` | `/api/report/{date}` | 指定日期（`YYYY-MM-DD`）報告 |
| `GET` | `/api/reports?limit=30` | 歷史列表（含數值指數欄，可畫趨勢） |

## 資料來源

| 類別 | 來源 | 備援 |
|---|---|---|
| 指數 / ETF / 類股 / 情緒 | yfinance | 示範資料 |
| 總體經濟（CPI / 殖利率 / 利率） | FRED API | 示範資料 |
| 財經 / 科技新聞 | RSS（DJ / CNBC / Ars / Verge） | 示範資料 |
| 新聞翻譯（繁中改寫） | Claude API（選用） | 保留原文 |

任何一項抓取失敗都會自動退回示範資料，確保輸出永遠完整。

## 目錄結構

```
Market_Crawler/
├── backend/
│   ├── app.py                FastAPI 路由
│   ├── config.py             設定與追蹤標的
│   ├── database.py           SQLite 模型與歸檔
│   ├── schemas.py            API 結構
│   ├── refresh.py            CLI：python -m backend.refresh
│   ├── crawler/              各資料源抓取模組（皆有示範備援）
│   └── services/             報告組裝
├── frontend/
│   └── src/
│       ├── App.jsx           看板主頁
│       └── components/       各區塊元件
└── docs/architecture.md      原始系統架構文件
```

## 注意事項（沿用架構文件 §六）

- **嚴禁投資建議**：所有內容只陳述已發生的客觀事實，不評論、不預測、不推薦。
- **共同基金 NAV**：每日結算一次，時效落差以標示截止日為準，不可靠者標 ⚠️。
- **最近交易日**：週末自動退回最近交易日（目前未含美國聯邦假日，可再擴充）。
