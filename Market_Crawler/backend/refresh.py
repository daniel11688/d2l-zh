"""CLI 進入點：`python -m backend.refresh`
等同對使用者說「更新」—— 抓取最新資料並歸檔，印出摘要。
"""
from __future__ import annotations

import logging
import sys

from .services.report_builder import refresh_report

logging.basicConfig(level=logging.INFO, format="%(message)s")


def main() -> int:
    status = sys.argv[1] if len(sys.argv) > 1 else "published"
    snapshot = refresh_report(status=status)
    idx = {i["key"]: i for i in snapshot["indices"]}
    print("─" * 40)
    print(f"市場科技快報｜{snapshot['date']}（{snapshot['status']}）")
    print("─" * 40)
    for key in ("dow", "sp500", "nasdaq"):
        i = idx.get(key, {})
        print(f"  {i.get('name')}: {i.get('close')} ({i.get('change_pct')}%)")
    print(f"  金融新聞 {len(snapshot['financial_news'])} 則 / "
          f"科技新聞 {len(snapshot['tech_news'])} 則")
    print("已寫入資料庫。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
