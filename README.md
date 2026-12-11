# KeptWord: Freelancer Milestone Escrow BRD

**A Business Analyst case study by Payaswini N.** A complete Business Requirements Document for milestone escrow and two-sided accountability, so Indian freelancers stop vanishing after the advance and clients stop vanishing before the final invoice.

![KeptWord showcase hero](docs/screenshots/hero-desktop.png)

## Live demo
**https://freelancer-milestone-escrow-brd.vercel.app** (static site in `site/`, meant to be imported on Vercel; see [Deploy](#deploy-on-vercel))

- `/` : the case study as an interactive showcase (fling ₹ coins into the escrow vault, toggle as-is/to-be maps, filter requirements, open user stories, search the traceability matrix)
- `/brd/` : the complete BRD, rendered from [`docs/BRD.md`](docs/BRD.md)

## 1. The problem
Razorpay's **Fix My Itch** list asks: *“Why do freelancers ghost projects after partial payments without accountability systems?”* (B2B Services, Itch score 76, [source](https://razorpay.com/m/fix-my-itch/)).

On Indian freelance projects, trust runs on a single advance payment and a chat thread. When a client pays 30-50% up front, some freelancers stop replying (the Fix My Itch question); when a freelancer delivers first, some clients vanish before the final invoice (58-61% of Indian freelancers have gone unpaid at least once, S3/S4). Neither side has a neutral place to hold money, a shared definition of “done”, or an early warning that the other side has gone quiet.

## 2. Why it matters
- India had ~7.7 million gig workers in 2020-21, projected to reach 23.5 million by 2029-30 (NITI Aayog, S2).
- 58-61% of Indian freelancers say they have gone unpaid at least once (S3, S4); ~72% have faced months-long delays or cancelled payments (S5).
- India has no statutory milestone or advance-payment protection for freelancers, so the structure has to come from the engagement itself (S6).

## 3. Approach
1. **Research** the problem from public sources (below) and the Fix My Itch listing.
2. **Baseline** with a seeded **SYNTHETIC** ledger of 2,400 FY2025-26 engagements at *Gigsquare*, a fictional marketplace whose rates are modelled on the public survey ranges; KPIs computed in **SQL on SQLite** (`sql/baseline_kpis.sql`) with Pandas.
3. **Write the BRD**: business objectives, scope, 10 stakeholders with interest/influence and RACI, as-is and to-be swimlane process maps, 22 functional requirements (MoSCoW), 12 non-functional requirements, business rules, 14 user stories with Gherkin-style acceptance criteria, a requirements traceability matrix (FR → objective → story → test → KPI), KPIs with targets, risks and assumptions.
4. **Ship** it as Jira-ready CSVs, an Excel workbook and a static showcase site.

### The proposed solution: KeptWord
- One milestone funded at a time into an **RBI-authorised Payment Aggregator's escrow** (KeptWord never holds funds itself, S7).
- **72-hour check-ins** with nudges; 5 days of silence flags the engagement **at risk**.
- **7-day review window, then auto-release** to the freelancer (Upwork uses 14 days, S8); **10 days of freelancer silence = auto-refund** to the client.
- Mediated disputes with release / refund / split, and a published **0-100 accountability score** for both sides.

## 4. Baseline findings (SYNTHETIC data)
| Metric | Baseline |
|---|---|
| Engagements ending with the freelancer ghosting | 11.3% |
| Engagements ending with the client ghosting | 8.4% |
| Disputes | 6.4% |
| Money stranded in failed engagements | ₹13,577,632 |
| Average days before silence is noticed | 22.9 |
| Engagements with written terms | 36.8% |

- Freelancer ghosting climbs with the advance (8.1% at 20% advance → 15.2% at 100%); client ghosting is worst with no advance (14.5%). One funded milestone at a time balances both.
- Deals split into 4 milestones stranded 62% less money per failure than single-payment deals.

![Baseline dashboard](docs/screenshots/baseline-dashboard.png)

## 5. KPIs and targets
| KPI | Baseline (SYNTHETIC) | Target |
|---|---|---|
| Freelancer ghost rate | 11.3% | ≤ 4% |
| Client ghost rate | 8.4% | ≤ 3% |
| Stranded ₹ per failure | ₹21,620 | −60% |
| Days to detect silence | 22.9 days | ≤ 5 days |
| On-platform value share | 41.0% | ≥ 75% |
| Written-scope coverage | 36.8% | 100% |
| Milestones released on time (North Star) | Not measured today | ≥ 90% |
| Dispute resolution time | Not measured today | ≤ 10 working days |

## 6. Deliverables
| File | What it is |
|---|---|
| [`docs/BRD.md`](docs/BRD.md) | The full BRD (also rendered at `/brd/`) |
| [`docs/requirements-traceability-matrix.csv`](docs/requirements-traceability-matrix.csv) | RTM: 34 requirements traced to objectives, stories, tests and KPIs |
| [`docs/user-stories-jira.csv`](docs/user-stories-jira.csv) | 14 user stories ready for Jira import |
| [`docs/keptword-brd-workbook.xlsx`](docs/keptword-brd-workbook.xlsx) | Excel workbook: stakeholders, FR, NFR, stories, RTM, KPIs, risks |
| [`docs/baseline-kpis.md`](docs/baseline-kpis.md) | All SQL baseline tables |
| [`sql/baseline_kpis.sql`](sql/baseline_kpis.sql) | SQL used for the baseline |
| [`data/synthetic/`](data/synthetic/) | The SYNTHETIC engagement ledger |
| `site/` | Static showcase (plain HTML/CSS/JS, data pre-exported to JSON) |

![As-is and to-be process maps](docs/screenshots/process-map.png)
![Requirements explorer](docs/screenshots/requirements.png)

<img src="docs/screenshots/mobile.png" alt="KeptWord showcase on mobile" width="300">

## 7. Tech stack
Python · Pandas · SQL (SQLite) · openpyxl (Excel) · Markdown · HTML/CSS/JavaScript · Canvas · Lenis · Motion · Vercel

**Design credits:** layout and motion follow Payaswini's design guide (candy palette, colour-blocked bento cards, a timq.xyz-style interactive HUD hero, Refero “Editorial magazine” + “Huge serif headlines” + “Playful & colorful” style families, View Transitions and clip-path wipes, marquee, frosted shrinking nav). Smooth scrolling by [Lenis](https://lenis.dev/) (MIT, bundled in `site/vendor/` with its licence) and the headline stagger by [Motion](https://motion.dev/) (MIT, CDN). The magnetic buttons, sliding pill toggle and frosted pill nav are recreated in plain JS/CSS after patterns seen on [21st.dev](https://21st.dev/) and [motion-primitives.com](https://motion-primitives.com/); no component code was copied.

## How to run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
./run_all.sh            # synthetic ledger -> SQL KPIs -> BRD, RTM, Jira CSV, workbook -> site/
cd site && python3 -m http.server 8000   # open http://localhost:8000
```

## Deploy on Vercel
Import the repo on Vercel with no changes: `vercel.json` sets **framework: null (Other)**, empty build and install commands and **outputDirectory: `site`**; the root directory stays empty and no environment variables are needed. `.vercelignore` keeps the Python files out so Vercel never tries a Python build. `robots.txt` and `sitemap.xml` are real files served as `text/plain` and `application/xml`.

## Sources
- **S1** [Razorpay Fix My Itch: “Why do freelancers ghost projects after partial payments without accountability systems?” (B2B Services, Itch score 76)](https://razorpay.com/m/fix-my-itch/)
- **S2** [NITI Aayog (June 2022), India’s Booming Gig and Platform Economy: 7.7 million gig workers in 2020-21, 23.5 million expected by 2029-30](https://www.pib.gov.in/PressReleasePage.aspx?PRID=1837277)
- **S3** [The Hindu (Jan 2018) on a PayPal survey of 500 Indian freelancers: ~61% have not been paid at least once; many are paid 2-4 weeks after invoicing](https://www.thehindu.com/business/india-largest-market-for-freelancers/article22406109.ece)
- **S4** [Razorpay blog: 58% of freelancers have experienced not getting paid at all for their work](https://razorpay.com/blog/individual-business-and-freelancers/)
- **S5** [Workafy survey of 200 freelancers (2023): ~72% faced payments delayed by months or cancelled](https://www.linkedin.com/feed/update/urn:li:activity:7042470385287634944)
- **S6** [OnEntrepreneur (Sep 2026): India has no statutory advance/milestone payment protection for freelancers; Skynova survey: ~4 in 10 freelancers lost income to an invoice dispute](https://onentrepreneur.com/what-business-owners-get-wrong-about-freelance-hiring-risk/)
- **S7** [RBI Guidelines on Regulation of Payment Aggregators and Payment Gateways (17 Mar 2020): PAs must hold collected funds in an escrow account with a scheduled commercial bank](https://www.rbi.org.in/scripts/FS_Notification.aspx?Id=11822)
- **S8** [Upwork Help: funded fixed-price milestones; the client has 14 days to review submitted work before funds auto-release](https://support.upwork.com/hc/en-us/articles/211063718-How-payments-for-milestones-and-fixed-price-contracts-work)

## Data note
Gigsquare and every engagement-level number are **SYNTHETIC** (seeded generator in `analysis/generate_synthetic.py`). Market facts are real and cited above. This is a portfolio case study, not advice.

---
Made by [Payaswini N](https://payaswini-portfolio-seven.vercel.app/) · [GitHub](https://github.com/payaswini126)
