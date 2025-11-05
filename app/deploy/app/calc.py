def compute_chain_metrics(prev: dict, now: dict) -> dict:
    out = {}
    for ts, row in now.items():
        p = prev.get(ts, {})
        oi = float(row.get("oi", row.get("open_interest", 0) or 0))
        vol = float(row.get("volume", 0) or 0)
        poi = float(p.get("oi", p.get("open_interest", 0) or 0))
        pvol = float(p.get("volume", 0) or 0)
        cvol = vol - pvol
        coi = oi - poi
        # Change in volume % = (CVol / OI) * 100
        cvol_pct = (cvol / oi * 100.0) if oi else 0.0
        out[ts] = {
            "oi": oi,
            "volume": vol,
            "coi": coi,
            "cvol": cvol,
            "cvol_pct": cvol_pct,
        }
    return out
