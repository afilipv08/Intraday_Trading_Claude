# Intraday_Trading_Claude

Dashboard for Filip's daily intraday trading analysis (scheduled task, Mon–Fri 16:45 Europe/Bucharest).
Live page: https://afilipv08.github.io/Intraday_Trading_Claude/

## How a run saves its result
- Write ONE file per run: `data/YYYY-MM-DD_HHMM_intraday.json` (launch date and time, Romanian time).
- Use exactly the format below. Prices in $, percentages as plain numbers. Any value that is not available = `null`, never estimated or invented.
- Values must be identical to the table saved in Notion (page "Trading").
- Validate with `python3 -m json.tool <file>`, commit only that file, push directly to `main`.
  The "Publish dashboard" workflow rebuilds `data/index.json` and publishes the site.
- Do not edit `index.html`, `build_index.py`, the workflow or older data files.

```json
{
  "date": "2026-12-01", "time": "16:45", "type": "intraday",
  "account_usd": 1000, "risk_pct": 1, "max_leverage": 5,
  "positions": [{
    "ticker": "LOGI", "name": "Logitech", "direction": "short",
    "entry_limit": 99.30, "sl": 100.50, "tp": 96.90,
    "sl_pct": 1.21, "tp_pct": 2.42, "sl_margin_pct": 6.04, "tp_margin_pct": 12.08,
    "leverage": 5, "rr": 2.0, "amount_usd": 165.5,
    "cancel_by": "2026-12-01 19:00", "close_by": "2026-12-01 22:45",
    "catalyst": "…", "technical": "…", "risk": "…", "status": "în așteptare"
  }],
  "no_trade_reason": null,
  "existing": [{"item": "LOGI short limită 99,30", "action": "…"}],
  "data_gaps": [],
  "sources": [{"title": "…", "url": "https://…"}],
  "notion_url": "https://app.notion.com/p/…"
}
```
`direction` is `long` or `short`. When no position qualifies (or the US market is closed), `positions` is `[]` and `no_trade_reason` explains why.
