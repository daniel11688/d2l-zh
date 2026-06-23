"""新聞抓取（財經 / 科技）。透過 RSS 取得近 24-48 小時新聞，
保留原文連結（架構文件 §5.2 Priority 1 補強），並可選用 Claude API
翻譯成繁體中文 + 改寫摘要（架構文件 §3.2 資料處理原則）。

無 feedparser / 無外網時退回示範資料；無 ANTHROPIC_API_KEY 時保留原文。
"""
from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone

from ..config import (
    ANTHROPIC_API_KEY,
    ANTHROPIC_MODEL,
    FINANCIAL_RSS,
    LIVE_FETCH,
    NEWS_LOOKBACK_HOURS,
    NEWS_MAX,
    NEWS_MIN,
    TECH_RSS,
)
from . import demo_data

log = logging.getLogger(__name__)

# 科技新聞類別關鍵字 → 標籤（架構文件 §3.1 類別標籤）。
TECH_CATEGORIES = {
    "AI": ["ai", "artificial intelligence", "llm", "model", "openai", "anthropic"],
    "半導體": ["chip", "semiconductor", "gpu", "nvidia", "tsmc", "wafer"],
    "雲端": ["cloud", "aws", "azure", "datacenter", "data center"],
    "資安": ["security", "breach", "hack", "ransomware", "vulnerability"],
    "軟體": ["software", "app", "saas", "platform"],
    "硬體": ["hardware", "device", "laptop", "phone", "robot"],
}


def _classify(title: str, summary: str) -> str:
    text = f"{title} {summary}".lower()
    for label, keywords in TECH_CATEGORIES.items():
        if any(kw in text for kw in keywords):
            return label
    return "其他"


def _parse_feed(urls: list[str], tech: bool) -> list[dict]:
    try:
        import feedparser
    except ImportError:
        return []

    cutoff = datetime.now(timezone.utc) - timedelta(hours=NEWS_LOOKBACK_HOURS)
    items: list[dict] = []
    for url in urls:
        try:
            feed = feedparser.parse(url)
        except Exception as exc:
            log.warning("RSS 解析失敗 %s：%s", url, exc)
            continue
        source = feed.feed.get("title", url)
        for entry in feed.entries:
            published = entry.get("published_parsed") or entry.get("updated_parsed")
            ts = (
                datetime(*published[:6], tzinfo=timezone.utc)
                if published
                else datetime.now(timezone.utc)
            )
            if ts < cutoff:
                continue
            title = entry.get("title", "").strip()
            summary = entry.get("summary", "").strip()[:280]
            item = {
                "title": title,
                "summary": summary,
                "source": source,
                "time": ts.isoformat(),
                "url": entry.get("link", ""),
            }
            if tech:
                item["category"] = _classify(title, summary)
            items.append(item)

    items.sort(key=lambda x: x["time"], reverse=True)
    return items[:NEWS_MAX]


def _translate(items: list[dict]) -> list[dict]:
    """選用：用 Claude 把標題與摘要改寫為繁體中文（事實陳述，不加評論）。"""
    if not items or not ANTHROPIC_API_KEY:
        return items
    try:
        import json as _json

        from anthropic import Anthropic
    except ImportError:
        return items

    client = Anthropic(api_key=ANTHROPIC_API_KEY)
    payload = [{"i": idx, "title": it["title"], "summary": it["summary"]} for idx, it in enumerate(items)]
    prompt = (
        "將以下新聞的 title 與 summary 翻譯／改寫為繁體中文。"
        "嚴禁任何投資建議、預測或推薦，只陳述客觀事實，摘要以自身語言改寫。"
        "回傳 JSON 陣列，每個元素含 i, title, summary 三鍵。\n"
        + _json.dumps(payload, ensure_ascii=False)
    )
    try:
        resp = client.messages.create(
            model=ANTHROPIC_MODEL,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}],
        )
        text = resp.content[0].text
        start, end = text.find("["), text.rfind("]") + 1
        translated = _json.loads(text[start:end])
        by_i = {t["i"]: t for t in translated}
        for idx, it in enumerate(items):
            if idx in by_i:
                it["title"] = by_i[idx].get("title", it["title"])
                it["summary"] = by_i[idx].get("summary", it["summary"])
    except Exception as exc:
        log.warning("翻譯失敗，保留原文：%s", exc)
    return items


def fetch_financial_news() -> list[dict]:
    if not LIVE_FETCH:
        return demo_data.demo_financial_news()
    items = _parse_feed(FINANCIAL_RSS, tech=False)
    if len(items) < NEWS_MIN:
        return demo_data.demo_financial_news()
    return _translate(items)


def fetch_tech_news() -> list[dict]:
    if not LIVE_FETCH:
        return demo_data.demo_tech_news()
    items = _parse_feed(TECH_RSS, tech=True)
    if len(items) < NEWS_MIN:
        return demo_data.demo_tech_news()
    return _translate(items)
