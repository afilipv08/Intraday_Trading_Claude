# Intraday_Trading_Claude

Dashboard for Filip's two separate daily trading analyses (Europe/Bucharest, Mon–Fri):
- **swing** at 09:17 (x2, 100 $ per order, method „Free-Data Funnel Scoring”) → `Trading_Swing_YYYY-MM-DD_HHMM.json` (scheduled task `Trading_Swing_0917`, Notion page `Trading_Swing_DD.MM.YYYY`)
- **intraday** at 16:45 (x5, 1% risk per position) → `Trading_Intraday_YYYY-MM-DD_HHMM.json` (scheduled task `Trading_Intraday_1645`, Notion page `Trading_Intraday_DD.MM.YYYY`)

Naming is the same everywhere: `Trading_<Type>_<details>` (evening check: `Trading_Verificare_2315`, Notion `Trading_Verificare_DD.MM.YYYY`).
Live page: https://afilipv08.github.io/Intraday_Trading_Claude/

## How a run saves its result
- Write ONE file per run: `data/Trading_Swing_YYYY-MM-DD_HHMM.json` or `data/Trading_Intraday_YYYY-MM-DD_HHMM.json` (launch date and time, Romanian time). Older files named `YYYY-MM-DD_HHMM_<type>.json` stay as they are.
- `model` is REQUIRED: the exact AI model that ran the analysis, as "Name (model-id)", e.g. `"Claude Opus 5.5 (claude-opus-5-5)"`. Take it from your own system information; never guess.
- Use exactly the format below. Prices in $, percentages as plain numbers. Any value that is not available = `null`, never estimated or invented.
- Values must be identical to the table saved in Notion (page "Trading").
- Validate with `python3 -m json.tool <file>`, commit only that file, push directly to `main`.
  The "Publish dashboard" workflow rebuilds `data/index.json` and publishes the site.
- Do not edit `index.html`, `build_index.py`, the workflow or older data files.
- Exception: the evening check (`Trading_Verificare_2315`) updates `data/results.json` (format below).

### Swing
```json
{
  "date": "2026-12-02", "time": "16:45", "type": "swing",
  "model": "Claude Opus 5.5 (claude-opus-5-5)",
  "account_usd": 229.84, "amount_per_order_usd": 100, "max_leverage": 2,
  "regime": "NEUTRAL (+1)",
  "positions": [{
    "ticker": "ABBV", "name": "AbbVie", "direction": "long", "sector": "XLV",
    "score": 1.25, "score_detail": "Q +2 · P 0 · T +1 · S +2",
    "entry_limit": 284.00, "sl": 273.20, "t1": 305.60, "tp": 316.40,
    "sl_pct": 3.80, "tp_pct": 11.41, "sl_margin_pct": 7.61, "tp_margin_pct": 22.82,
    "leverage": 2, "rr": 3.0, "amount_usd": 100,
    "pnl_usd": {"sl": -7.91, "t1": 14.91, "tp": 22.52},
    "costs": "comision 0,30 $ + spread 0,08 $; overnight 0,06 $/noapte",
    "cancel_by": "2026-12-04 22:45", "close_by": "2027-01-14 22:45",
    "catalyst": "…", "technical": "…", "risk": "…", "status": "în așteptare"
  }],
  "watch": [{"ticker": "AMGN", "score": 0.95, "trigger": "…"}],
  "no_trade_reason": null,
  "existing": [{"item": "ABBV long MIT 284,00", "action": "păstrează"}],
  "data_gaps": [],
  "sources": [{"title": "…", "url": "https://…"}],
  "notion_url": "https://app.notion.com/p/…"
}
```
`rr` = TP vs SL (T2 = 3R); `t1` = +2R, where the SL moves to entry.

### Intraday
Same fields (including the required `model`) without `t1`, `score`, `pnl_usd`, `watch`, `regime`; uses `risk_pct` instead of `amount_per_order_usd`.

`direction` is `long` or `short`. When no position qualifies (or the US market is closed), `positions` is `[]` and `no_trade_reason` explains why.

## Results (`data/results.json`, written by `Trading_Verificare_2315`)
```json
{"updated": "YYYY-MM-DD HH:MM", "items": [{
  "file": "Trading_Intraday_2026-12-07_1645.json", "ticker": "SHOP",
  "placed": false, "state": "expirat", "outcome": "sl", "r": -1, "margin_pct": -4.41,
  "pnl_usd": null, "price": null, "fill": null, "note": "short, max 100 chars",
  "checked": "2026-12-07", "url": "https://app.notion.com/p/…"}]}
```
- One item per (`file`, `ticker`): update it, never duplicate or delete others.
- `state`: `în așteptare` | `deschis` | `închis` | `expirat` | `anulat`.
- `outcome`: `tp` | `sl` | `be` | `time` (closed at deadline) | `manual` | `no_entry` | `open` | `pending`.
- `placed: false` = hypothetical (order never sent): `r` and `margin_pct` are simulated, `pnl_usd` is null.
- `placed: true` = real eToro position. Do not add manual trades without a plan, transfers or balances: the page is public.
