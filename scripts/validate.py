"""Check trades.json before pushing. Run: python3 scripts/validate.py"""
import json, re, sys
d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "trades.json"))
errs = []
m = d.get("meta", {})
for k in ("updated", "fyStart", "taxRate", "cess"):
    if k not in m: errs.append(f"meta.{k} missing")
for i, t in enumerate(d.get("trades", [])):
    w = f"trade {i+1} ({t.get('date')} {t.get('symbol')})"
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(t.get("date", ""))): errs.append(f"{w}: bad date")
    if not t.get("symbol"): errs.append(f"{w}: symbol missing")
    for k in ("qty", "buy", "sell", "brokerage", "charges"):
        v = t.get(k)
        if not isinstance(v, (int, float)) or v < 0 or (k in ("qty", "buy", "sell") and v == 0): errs.append(f"{w}: {k} must be a positive number")
    if t.get("entry") not in ("Market", "Limit"): errs.append(f"{w}: entry must be Market or Limit")
    for k in ("stop", "target"):
        if t.get(k) is not None and not isinstance(t.get(k), (int, float)): errs.append(f"{w}: {k} must be a number or null")
    if isinstance(t.get("buy"), (int, float)) and t.get("buy") and isinstance(t.get("sell"), (int, float)) and abs(t["sell"] / t["buy"] - 1) > 0.2:
        errs.append(f"{w}: buy and sell differ by more than 20%, check prices")
print("\n".join(errs) if errs else f"OK: {len(d['trades'])} trades")
sys.exit(1 if errs else 0)
