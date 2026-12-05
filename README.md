# Trade Tracker

A personal intraday trade tracker, hosted on GitHub Pages and built for phone screens.

- `index.html` is the whole app: one page with no build step.
- `trades.json` is the data. Each trade is one round trip (a buy and its matching sell).

## Trade fields

| Field | Meaning |
| --- | --- |
| `date` | Trade date, `YYYY-MM-DD` |
| `symbol` | NSE symbol |
| `qty` | Shares |
| `buy` / `sell` | Average fill prices |
| `brokerage` | Brokerage for both legs (₹) |
| `charges` | STT, exchange, GST, stamp duty and SEBI fees for both legs (₹) |
| `estimated` | `true` until the contract note confirms the charges |
| `entry` | `Market` or `Limit` |
| `stop` / `target` | Planned levels, or `null` |
| `note` | Optional |

## How it calculates

- Net = (sell − buy) × qty − brokerage − charges.
- Income tax is a provision at your slab rate plus cess (default 30% + 4% = 31.2%) on positive net profit for the period shown. All trades are intraday, so all profit is speculative business income.
- Goal progress uses `meta.goal` (₹30 lakh) against all-time profit after charges and income tax, taxed per financial year.
- Intraday turnover for ITR-3 is the sum of each trade's gross profit or loss, ignoring the sign.

Run `python3 scripts/validate.py` before every push. The page also skips any entry it can't read, so one bad row won't blank it.
- The tax rate and theme are saved in your browser, on each device separately.

The tax figures are estimates for planning, not tax advice.
