"""Salary normalisation in pure Python - never let LLM guess conversions."""
import statistics
from typing import List, Dict

def annualize(amount: float, period: str) -> float:
    p = (period or "annual").lower()
    if p in ("hour", "hourly", "hr"):
        return amount * 2080
    if p in ("month", "monthly"):
        return amount * 12
    if p in ("week", "weekly"):
        return amount * 52
    if p in ("day", "daily"):
        return amount * 260
    return amount

def normalize_posting(p: Dict) -> Dict:
    """Adzuna fields: salary_min, salary_max, salary_is_predicted. Returns annual min/max or None."""
    mn = p.get("salary_min")
    mx = p.get("salary_max")
    # Adzuna IN salaries are annual INR already in most cases. If a posting is hourly/monthly, caller can pass salary_period.
    period = p.get("salary_period", "annual")
    if mn is None and mx is None:
        return {**p, "annual_min": None, "annual_max": None, "has_salary": False}
    if mn is not None:
        mn = annualize(float(mn), period)
    if mx is not None:
        mx = annualize(float(mx), period)
    return {**p, "annual_min": mn, "annual_max": mx, "has_salary": True}

def salary_stats(postings: List[Dict]):
    """Returns median, middle-50% (p25-p75), share disclosing pay. Only disclosed salaries used."""
    vals = []
    for p in postings:
        n = normalize_posting(p)
        if n.get("has_salary"):
            # Use midpoint if both present, else the one present
            if n["annual_min"] is not None and n["annual_max"] is not None:
                vals.append((n["annual_min"] + n["annual_max"]) / 2)
            elif n["annual_min"] is not None:
                vals.append(n["annual_min"])
            else:
                vals.append(n["annual_max"])
    if not vals:
        return {"median": None, "p25": None, "p75": None, "share_disclosing": 0.0, "n_with_salary": 0}
    vals_sorted = sorted(vals)
    def pct(q):
        # Use statistics.quantiles when possible for proper middle-50%
        try:
            qs = statistics.quantiles(vals_sorted, n=4, method='inclusive')
            return qs[0] if q==0.25 else qs[2]
        except Exception:
            idx = int(q * (len(vals_sorted)-1))
            return vals_sorted[idx]
    return {
        "median": statistics.median(vals),
        "p25": pct(0.25),
        "p75": pct(0.75),
        "share_disclosing": round(len(vals)/len(postings), 2) if postings else 0,
        "n_with_salary": len(vals),
        "min": min(vals),
        "max": max(vals),
    }
