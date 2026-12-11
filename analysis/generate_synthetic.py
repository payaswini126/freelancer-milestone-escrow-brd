"""Generate a seeded SYNTHETIC engagement ledger for a fictional Indian freelance marketplace ("Gigsquare").

Nothing here is real company data. Rates are calibrated loosely to public survey ranges cited in the README
(e.g. 58-61% of Indian freelancers have gone unpaid at least once in their careers) so the BRD baseline is plausible.
Output: data/synthetic/engagements_fy2025_26.csv
"""
import csv, random
from datetime import date, timedelta
from pathlib import Path

random.seed(20261211)
OUT = Path(__file__).resolve().parents[1] / "data/synthetic/engagements_fy2025_26.csv"
CATS = [("Web development", 85000, 0.26), ("UI/UX design", 42000, 0.18), ("Content & SEO", 18000, 0.17),
        ("Video editing", 26000, 0.12), ("Mobile apps", 140000, 0.10), ("Data & analytics", 60000, 0.09),
        ("Marketing", 30000, 0.08)]
CITIES = ["Bengaluru", "Mumbai", "Delhi NCR", "Pune", "Hyderabad", "Chennai", "Kolkata", "Jaipur", "Kochi", "Indore"]
START = date(2025, 4, 1)

def pick_cat():
    r, acc = random.random(), 0
    for c in CATS:
        acc += c[2]
        if r <= acc:
            return c
    return CATS[-1]

rows = []
for i in range(1, 2401):
    cat, base, _ = pick_cat()
    budget = int(round(random.lognormvariate(0, 0.55) * base / 500) * 500) or 5000
    advance_pct = random.choices([0, 20, 30, 50, 100], [0.14, 0.18, 0.30, 0.31, 0.07])[0]
    contract = random.random() < 0.37  # Workana: only ~37% of Indian freelancers use contracts
    milestones = random.choices([1, 2, 3, 4], [0.52, 0.24, 0.16, 0.08])[0]
    tenure = random.choices(["New (<6 mo)", "6-24 mo", "2+ yrs"], [0.38, 0.40, 0.22])[0]
    on_platform_pay = random.random() < 0.41  # rest paid by UPI/bank transfer off-platform
    # risk model (synthetic): bigger advances + no contract + single milestone + new freelancer -> more ghosting
    p_fg = 0.035 + 0.0011 * advance_pct + (0.03 if not contract else 0) + (0.04 if milestones == 1 else 0.012 * (4 - milestones)) \
        + (0.03 if tenure.startswith("New") else 0) - (0.02 if on_platform_pay else 0)
    p_cg = 0.06 + (0.05 if advance_pct == 0 else 0) + (0.035 if not contract else 0) - 0.0006 * advance_pct \
        + (0.035 if milestones == 1 else 0.01 * (4 - milestones)) - (0.02 if on_platform_pay else 0)
    p_dis = 0.05 + (0.025 if not contract else 0)
    r = random.random()
    if r < p_fg:
        outcome = "Freelancer ghosted"
    elif r < p_fg + p_cg:
        outcome = "Client ghosted"
    elif r < p_fg + p_cg + p_dis:
        outcome = "Disputed"
    elif r < p_fg + p_cg + p_dis + 0.04:
        outcome = "Cancelled mutually"
    else:
        outcome = "Completed"
    advance = budget * advance_pct // 100
    if outcome == "Freelancer ghosted":
        delivered_pct = random.choice([0, 0, 10, 20, 30, 40])
        at_risk = max(advance - budget * delivered_pct // 100, 0)
        days_detect = random.randint(6, 34)
    elif outcome == "Client ghosted":
        delivered_pct = random.choice([60, 80, 100, 100])
        at_risk = max(budget * delivered_pct // 100 - advance, 0)
        days_detect = random.randint(9, 60)
    elif outcome == "Disputed":
        delivered_pct = random.choice([50, 70, 90, 100])
        at_risk = int(budget * random.uniform(0.15, 0.5))
        days_detect = random.randint(4, 21)
    else:
        delivered_pct = 100 if outcome == "Completed" else random.choice([20, 40])
        at_risk, days_detect = 0, 0
    at_risk = int(at_risk / milestones ** 0.5)  # smaller milestones cap how much money any one failure strands
    started = START + timedelta(days=random.randint(0, 364))
    rows.append({
        "engagement_id": f"GSQ-{i:05d}", "start_date": started.isoformat(), "category": cat,
        "client_city": random.choice(CITIES), "budget_inr": budget, "advance_pct": advance_pct, "advance_inr": advance,
        "written_contract": int(contract), "milestones": milestones, "freelancer_tenure": tenure,
        "paid_on_platform": int(on_platform_pay), "outcome": outcome, "delivered_pct": delivered_pct,
        "amount_at_risk_inr": at_risk, "days_to_detect": days_detect,
        "support_tickets": 0 if outcome == "Completed" else random.randint(1, 6),
    })

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
print(f"wrote {len(rows)} SYNTHETIC engagements -> {OUT.relative_to(OUT.parents[2])}")
