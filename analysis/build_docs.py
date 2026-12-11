"""Build docs/BRD.md, docs/requirements-traceability-matrix.csv, docs/user-stories-jira.csv and docs/keptword-brd-workbook.xlsx."""
import csv, json
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
import brd_data as D

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
B = json.loads((ROOT / "site/data/baseline.json").read_text())
H = B["headline"]


def inr(n):
    s = str(int(n)); last3, rest = s[-3:], s[:-3]
    parts = []
    while len(rest) > 2:
        parts.insert(0, rest[-2:]); rest = rest[:-2]
    if rest: parts.insert(0, rest)
    return "₹" + ",".join(parts + [last3]) if parts else "₹" + last3


def kpi_baseline(key):
    if key is None:
        return "Not measured today"
    v = H[key]
    if key == "avg_stranded_per_failure":
        return inr(v)
    if key == "avg_days_to_detect":
        return f"{v} days"
    return f"{v}%"


def table(cols, rows):
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    out += ["| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rows]
    return "\n".join(out)

# RTM: FR -> objective -> stories -> test case -> KPI
story_by_fr = {}
for s in D.STORIES:
    for fr in [x.strip() for x in s[4].split(",")]:
        story_by_fr.setdefault(fr, []).append(s[0])
kpi_by_bo = {}
for k in D.KPIS:
    for bo in [x.strip() for x in k[4].replace("All", "BO-1, BO-2, BO-3, BO-4, BO-5").split(",")]:
        kpi_by_bo.setdefault(bo, []).append(k[0])
RTM = []
for i, fr in enumerate(D.FR, 1):
    bos = [b.strip() for b in fr[4].replace("BO-1..5", "BO-1, BO-2, BO-3, BO-4, BO-5").split(",")]
    kpis = sorted({k for b in bos for k in kpi_by_bo.get(b, [])})
    stories = story_by_fr.get(fr[0], [])
    RTM.append({"Requirement": fr[0], "Area": fr[1], "Priority": fr[3], "Business objective": ", ".join(bos),
                "User stories": ", ".join(stories) or "(covered by ops runbook)", "Test case": f"TC-{i:02d}",
                "KPI": "; ".join(kpis), "Status": "Approved for build" if fr[3] == "Must" else "Backlog"})
for n in D.NFR:
    RTM.append({"Requirement": n[0], "Area": n[1], "Priority": n[3], "Business objective": "BO-1..5 (quality)",
                "User stories": "US-09" if n[0] == "NFR-04" else "(non-functional)", "Test case": f"NT-{n[0][-2:]}",
                "KPI": "Uptime / recon / audit checks", "Status": "Approved for build" if n[3] == "Must" else "Backlog"})

DOCS.mkdir(exist_ok=True)
with (DOCS / "requirements-traceability-matrix.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(RTM[0])); w.writeheader(); w.writerows(RTM)
with (DOCS / "user-stories-jira.csv").open("w", newline="") as f:
    w = csv.writer(f); w.writerow(["Issue Type", "Issue key", "Summary", "Description", "Acceptance Criteria", "Priority", "Story Points", "Labels", "Linked requirements"])
    for s in D.STORIES:
        pr = {"Must": "Highest", "Should": "High", "Could": "Medium"}[s[5]]
        w.writerow(["Story", s[0], s[2][:90], s[2], s[3], pr, s[6], f"keptword {s[1].lower().replace(' ', '-')}", s[4]])

def mermaid(flow, title):
    lines = ["```mermaid", "flowchart LR"]
    for lane in flow["lanes"]:
        sid = lane.replace(" ", "_")
        lines.append(f"  subgraph {sid}[{lane}]")
        for st in flow["steps"]:
            if st[0] == lane:
                lines.append(f"    {st[1]}[\"{st[1]} {st[2].replace(chr(34), '')}\"]")
        lines.append("  end")
    ids = [s[1] for s in flow["steps"]]
    lines.append("  " + " --> ".join(ids))
    cls = "pain" if any(s[3] == "pain" for s in flow["steps"]) else "new"
    lines.append("  classDef pain fill:#F26B5B,color:#15131F,stroke:#15131F;")
    lines.append("  classDef new fill:#DFFF3A,color:#15131F,stroke:#15131F;")
    tagged = [s[1] for s in flow["steps"] if s[3] in ("pain", "new")]
    if tagged:
        lines.append(f"  class {','.join(tagged)} {cls};")
    lines.append("```")
    return "\n".join(lines)

fail_n = sum(r["n"] for r in B["by_outcome"] if r["outcome"] in ("Freelancer ghosted", "Client ghosted", "Disputed"))
md = f"""# Business Requirements Document: {D.PRODUCT}
**Milestone escrow and two-sided accountability for Indian freelance projects**

| Field | Detail |
|---|---|
| Organisation | {D.ORG} |
| Author | Payaswini N, Business Analyst |
| Version / date | 1.0 · 11 Dec 2026 |
| Status | Draft for sponsor sign-off |
| Problem source | Razorpay Fix My Itch, B2B Services, Itch score 76 ([S1]({D.SOURCES[0][2]})) |

## 1. Executive summary
{D.PROBLEM}

{D.PRODUCT} replaces the single off-platform advance with **funded milestones held in a Payment Aggregator escrow**, a **72-hour check-in rhythm** that surfaces silence early, **automatic release or refund on clear timers**, and a **public accountability score** for both sides. In the SYNTHETIC FY2025-26 baseline of {H['engagements']:,} engagements ({inr(H['gmv_inr'])} GMV), **{H['freelancer_ghost_pct']}%** of engagements ended with the freelancer ghosting, **{H['client_ghost_pct']}%** with the client ghosting and **{H['dispute_pct']}%** in disputes, stranding **{inr(H['stranded_inr'])}**. Silence took **{H['avg_days_to_detect']} days** on average to surface.

## 2. Background and evidence
- India had an estimated 7.7 million gig workers in 2020-21, expected to reach 23.5 million by 2029-30 ([S2]({D.SOURCES[1][2]})).
- 58-61% of Indian freelancers say they have not been paid at least once ([S3]({D.SOURCES[2][2]}), [S4]({D.SOURCES[3][2]})); ~72% have faced months-long delays or cancelled payments ([S5]({D.SOURCES[4][2]})).
- There is no statutory milestone or advance-payment protection for freelancers in India; structure has to come from the engagement itself ([S6]({D.SOURCES[5][2]})).
- The ghosting runs both ways: the Fix My Itch question is about freelancers who disappear after a partial payment ([S1]({D.SOURCES[0][2]})).
- Escrow-style holding of customer funds must sit with an RBI-authorised payment aggregator's escrow account ([S7]({D.SOURCES[6][2]})). Global marketplaces use funded milestones with a review window (Upwork: 14 days, then auto-release, [S8]({D.SOURCES[7][2]})).

## 3. Business objectives
{table(["ID", "Objective"], D.GOALS)}

## 4. Scope
**In scope (v1):** fixed-price engagements in INR between Indian clients and freelancers on Gigsquare; milestone scopes, funding, check-ins, submissions, release/refund timers, disputes, accountability score, KYC above ₹10,000, ledger and reconciliation, ops dashboard.

**Out of scope:** hourly contracts, cross-border payments and FX, lending/advances against milestones, legal recovery of past off-platform losses.

## 5. Stakeholders
{table(["Stakeholder", "Role", "Interest", "Influence", "Needs from KeptWord", "RACI (BRD sign-off)"], D.STAKEHOLDERS)}

## 6. As-is process (today)
{mermaid(D.AS_IS, "As-is")}

Pain points (red): scope in chat only (A1-A2), money moves off-platform so Gigsquare cannot protect it (A3, A6), silence is noticed only after ~{round(H['avg_days_to_detect'])} days (A5), and there is nothing to release or refund (A8).

## 7. To-be process (with {D.PRODUCT})
{mermaid(D.TO_BE, "To-be")}

New controls (lime): signed milestone scope (T1), one milestone funded at a time (T2), visible funding and 72-hour check-ins (T3-T4), and timer-based release or refund (T7) feeding the accountability score (T8).

## 8. Baseline analysis (SYNTHETIC data, SQL in `sql/baseline_kpis.sql`)
**Ghost rates by advance size**

{table(["Advance %", "Engagements", "Freelancer ghosted %", "Client ghosted %"], [(r['advance_pct'], r['n'], r['freelancer_ghost_pct'], r['client_ghost_pct']) for r in B['by_advance']])}

Bigger advances shift the risk to the client (freelancer ghosting climbs with the advance), while zero advance shifts it to the freelancer. Funding one milestone at a time balances both.

**Failure rate and exposure by number of milestones**

{table(["Milestones", "Engagements", "Failure %", "Avg ₹ stranded per failure"], [(r['milestones'], r['n'], r['failure_pct'], inr(r['avg_stranded_inr'])) for r in B['by_milestones']])}

**Written terms**

{table(["Terms", "Engagements", "Failure %"], [(r['terms'], r['n'], r['failure_pct']) for r in B['by_contract']])}

## 9. Functional requirements
{table(["ID", "Area", "Requirement", "Priority (MoSCoW)", "Objective"], D.FR)}

## 10. Non-functional requirements
{table(["ID", "Category", "Requirement", "Priority"], D.NFR)}

## 11. Business rules
- BR-1: Only one milestone may be funded and open at a time unless the client opts in to a larger advance (FR-06).
- BR-2: Review window 7 days from submission; no action = release (FR-12).
- BR-3: 10 days of freelancer silence on a funded milestone with no submission = refund (FR-13).
- BR-4: Maximum 2 change-request rounds per milestone (FR-11).
- BR-5: Funds under dispute stay frozen in escrow; only a mediator decision can release, refund or split (FR-14, FR-15).

## 12. User stories
{table(["ID", "Persona", "Story", "Acceptance criteria", "Requirements", "Priority", "Points"], D.STORIES)}

Jira-ready import: `docs/user-stories-jira.csv`.

## 13. Requirements traceability matrix
{table(list(RTM[0]), [list(r.values()) for r in RTM])}

## 14. KPIs and targets
{table(["KPI", "Baseline (SYNTHETIC)", "Target (2 quarters after launch)", "Definition", "Objective"], [(k[0], kpi_baseline(k[1]), k[2], k[3], k[4]) for k in D.KPIS])}

## 15. Risks
{table(["ID", "Risk", "Likelihood", "Mitigation"], D.RISKS)}

## 16. Assumptions and constraints
""" + "\n".join(f"- {a}" for a in D.ASSUMPTIONS) + f"""

## 17. Sources
""" + "\n".join(f"- **{s[0]}** {s[1]}. <{s[2]}>" for s in D.SOURCES) + """

---
Prepared by Payaswini N as a Business Analyst portfolio case study. Gigsquare and all engagement data are SYNTHETIC; the market facts above are real and cited.
"""
(DOCS / "BRD.md").write_text(md)

wb = Workbook()
def sheet(name, cols, rows, first=False):
    ws = wb.active if first else wb.create_sheet()
    ws.title = name
    ws.append(cols)
    for r in rows:
        ws.append(list(r))
    for c in ws[1]:
        c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="DFFF3A")
    for col in ws.columns:
        ws.column_dimensions[col[0].column_letter].width = min(60, max(10, max(len(str(c.value or "")) for c in col) + 2))
        for c in col: c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"
sheet("Stakeholders", ["Stakeholder", "Role", "Interest", "Influence", "Needs", "RACI"], D.STAKEHOLDERS, first=True)
sheet("Functional", ["ID", "Area", "Requirement", "Priority", "Objective"], D.FR)
sheet("Non-functional", ["ID", "Category", "Requirement", "Priority"], D.NFR)
sheet("User stories", ["ID", "Persona", "Story", "Acceptance", "Requirements", "Priority", "Points"], D.STORIES)
sheet("RTM", list(RTM[0]), [list(r.values()) for r in RTM])
sheet("KPIs", ["KPI", "Baseline", "Target", "Definition", "Objective"], [(k[0], kpi_baseline(k[1]), k[2], k[3], k[4]) for k in D.KPIS])
sheet("Risks", ["ID", "Risk", "Likelihood", "Mitigation"], D.RISKS)
wb.save(DOCS / "keptword-brd-workbook.xlsx")

(ROOT / "site/data/brd.json").write_text(json.dumps({
    "stakeholders": D.STAKEHOLDERS, "fr": D.FR, "nfr": D.NFR, "stories": D.STORIES, "rtm": RTM,
    "kpis": [(k[0], kpi_baseline(k[1]), k[2], k[3], k[4]) for k in D.KPIS], "sources": D.SOURCES}, ensure_ascii=False, indent=1))
print(f"BRD.md {len(md):,} chars · {len(D.FR)} FR · {len(D.NFR)} NFR · {len(D.STORIES)} stories · {len(RTM)} RTM rows")
