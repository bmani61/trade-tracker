# Trade Tracker

A personal intraday trade tracker, hosted on GitHub Pages and built for phone screens.

- `index.html` is the whole app: one page with no build step.
- `trades.json` is the data. Each trade is one round trip (a buy and its matching sell).

## Trade fields

| Field | Meaning |
| --- | --- |
| `date` | Trade date, `YYYY-MM-DD` |
| `symbol` | NSE symbol |
| `product` | Intraday, Delivery, etc. |
| `qty` | Shares |
| `buy` / `sell` | Average fill prices |
| `brokerage` | Brokerage for both legs (₹) |
| `charges` | STT, exchange, GST, stamp duty and SEBI fees for both legs (₹) |
| `estimated` | `true` until the contract note confirms the charges |
| `note` | Optional |

## How it calculates

- Net = (sell − buy) × qty − brokerage − charges.
- Income tax is a provision at your slab rate (default 30%, with optional 4% cess) on positive net profit for the period shown.
- The tax rate and theme are saved in your browser, on each device separately.

The tax figures are estimates for planning, not tax advice.
