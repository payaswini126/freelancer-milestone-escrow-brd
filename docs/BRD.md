# Business Requirements Document: KeptWord
**Milestone escrow and two-sided accountability for Indian freelance projects**

| Field | Detail |
|---|---|
| Organisation | Gigsquare (fictional Indian freelance marketplace; all company data is SYNTHETIC) |
| Author | Payaswini N, Business Analyst |
| Version / date | 1.0 · 11 Dec 2026 |
| Status | Draft for sponsor sign-off |
| Problem source | Razorpay Fix My Itch, B2B Services, Itch score 76 ([S1](https://razorpay.com/m/fix-my-itch/)) |

## 1. Executive summary
On Indian freelance projects, trust runs on a single advance payment and a chat thread. When a client pays 30-50% up front, some freelancers stop replying (the Fix My Itch question); when a freelancer delivers first, some clients vanish before the final invoice (58-61% of Indian freelancers have gone unpaid at least once, S3/S4). Neither side has a neutral place to hold money, a shared definition of “done”, or an early warning that the other side has gone quiet.

KeptWord replaces the single off-platform advance with **funded milestones held in a Payment Aggregator escrow**, a **72-hour check-in rhythm** that surfaces silence early, **automatic release or refund on clear timers**, and a **public accountability score** for both sides. In the SYNTHETIC FY2025-26 baseline of 2,400 engagements (₹16,64,73,000 GMV), **11.3%** of engagements ended with the freelancer ghosting, **8.4%** with the client ghosting and **6.4%** in disputes, stranding **₹1,35,77,632**. Silence took **22.9 days** on average to surface.

## 2. Background and evidence
- India had an estimated 7.7 million gig workers in 2020-21, expected to reach 23.5 million by 2029-30 ([S2](https://www.pib.gov.in/PressReleasePage.aspx?PRID=1837277)).
- 58-61% of Indian freelancers say they have not been paid at least once ([S3](https://www.thehindu.com/business/india-largest-market-for-freelancers/article22406109.ece), [S4](https://razorpay.com/blog/individual-business-and-freelancers/)); ~72% have faced months-long delays or cancelled payments ([S5](https://www.linkedin.com/feed/update/urn:li:activity:7042470385287634944)).
- There is no statutory milestone or advance-payment protection for freelancers in India; structure has to come from the engagement itself ([S6](https://onentrepreneur.com/what-business-owners-get-wrong-about-freelance-hiring-risk/)).
- The ghosting runs both ways: the Fix My Itch question is about freelancers who disappear after a partial payment ([S1](https://razorpay.com/m/fix-my-itch/)).
- Escrow-style holding of customer funds must sit with an RBI-authorised payment aggregator's escrow account ([S7](https://www.rbi.org.in/scripts/FS_Notification.aspx?Id=11822)). Global marketplaces use funded milestones with a review window (Upwork: 14 days, then auto-release, [S8](https://support.upwork.com/hc/en-us/articles/211063718-How-payments-for-milestones-and-fixed-price-contracts-work)).

## 3. Business objectives
| ID | Objective |
|---|---|
| BO-1 | Cut freelancer ghosting after an advance from 11.3% to ≤ 4% of engagements within 2 quarters of launch |
| BO-2 | Cut client non-payment after delivery from 8.4% to ≤ 3% |
| BO-3 | Reduce money stranded per failed engagement by 60% by capping exposure at one funded milestone |
| BO-4 | Detect a silent counterparty in ≤ 5 days instead of ~23 days |
| BO-5 | Move 75% of engagement value on-platform (from 41%) so it is covered by protection and the take rate |

## 4. Scope
**In scope (v1):** fixed-price engagements in INR between Indian clients and freelancers on Gigsquare; milestone scopes, funding, check-ins, submissions, release/refund timers, disputes, accountability score, KYC above ₹10,000, ledger and reconciliation, ops dashboard.

**Out of scope:** hourly contracts, cross-border payments and FX, lending/advances against milestones, legal recovery of past off-platform losses.

## 5. Stakeholders
| Stakeholder | Role | Interest | Influence | Needs from KeptWord | RACI (BRD sign-off) |
|---|---|---|---|---|---|
| Clients (SMEs, startups, D2C brands) | Buyer of services | High | High | Pay only for delivered work; a refund path if the freelancer goes silent | C |
| Freelancers | Seller of services | High | High | Proof the money exists before starting; guaranteed release on approval or timeout | C |
| Head of Marketplace (sponsor) | Owns GMV, take rate and NPS | High | High | Fewer failed projects, more on-platform GMV | A |
| Trust & Safety | Fraud, KYC, accountability scores | High | Medium | Signals for silent parties, repeat offenders and collusion | R |
| Dispute desk (mediators) | Resolves contested milestones | High | Medium | Evidence in one place, clear SLAs and split rules | R |
| Finance & Treasury | Reconciliation, payouts, TDS/GST | Medium | High | Ledger that ties every rupee to a milestone and the PA escrow | C |
| Payment Aggregator partner (RBI-authorised) | Holds funds in escrow (S7) | Medium | High | Clear instructions: hold, release, refund, split | C |
| Legal & Compliance | Terms, RBI PA rules, DPDP Act 2023 | Medium | High | No direct holding of customer funds; consent and data minimisation | C |
| Customer Support | Handles tickets today | Medium | Low | Fewer “he stopped replying” tickets; self-serve status | I |
| Product & Engineering | Builds KeptWord | High | Medium | Unambiguous FR/NFR, acceptance criteria and priorities | R |

## 6. As-is process (today)
```mermaid
flowchart LR
  subgraph Client[Client]
    A1["A1 Posts a brief in chat; scope lives in messages"]
    A5["A5 Freelancer goes quiet → client chases for ~23 days"]
  end
  subgraph Freelancer[Freelancer]
    A2["A2 Quotes a lump sum; 63% work without a written contract"]
    A4["A4 Works; progress updates are ad hoc"]
    A7["A7 Or: delivers in full → client stops replying before final payment"]
  end
  subgraph Gigsquare[Gigsquare]
    A6["A6 Support ticket; platform cannot see off-platform money"]
  end
  subgraph Money[Money]
    A3["A3 Client sends 30-50% advance by UPI / bank, off-platform"]
    A8["A8 Nothing to refund or release; loss written off"]
  end
  A1 --> A2 --> A3 --> A4 --> A5 --> A6 --> A7 --> A8
  classDef pain fill:#F26B5B,color:#15131F,stroke:#15131F;
  classDef new fill:#DFFF3A,color:#15131F,stroke:#15131F;
  class A1,A2,A3,A5,A6,A7,A8 pain;
```

Pain points (red): scope in chat only (A1-A2), money moves off-platform so Gigsquare cannot protect it (A3, A6), silence is noticed only after ~23 days (A5), and there is nothing to release or refund (A8).

## 7. To-be process (with KeptWord)
```mermaid
flowchart LR
  subgraph Client[Client]
    T1["T1 Builds a scope with 2-6 milestones from a template; both sign"]
    T6["T6 Approves, requests changes (max 2 rounds) or disputes within 7 days"]
  end
  subgraph Freelancer[Freelancer]
    T3["T3 Sees “Funded ✓” and starts; posts check-ins every 72 h"]
    T5["T5 Submits milestone with evidence (files, links, demo)"]
  end
  subgraph KeptWord[KeptWord]
    T4["T4 Silence radar: no check-in in 72 h → nudge; 5 days → at-risk flag"]
    T8["T8 Updates both accountability scores; next milestone is funded"]
  end
  subgraph PA_escrow[PA escrow]
    T2["T2 Client funds milestone 1 (only) into PA escrow"]
    T7["T7 Release on approval or 7-day timeout; refund if freelancer is silent 10 days"]
  end
  T1 --> T2 --> T3 --> T4 --> T5 --> T6 --> T7 --> T8
  classDef pain fill:#F26B5B,color:#15131F,stroke:#15131F;
  classDef new fill:#DFFF3A,color:#15131F,stroke:#15131F;
  class T1,T2,T3,T4,T7,T8 new;
```

New controls (lime): signed milestone scope (T1), one milestone funded at a time (T2), visible funding and 72-hour check-ins (T3-T4), and timer-based release or refund (T7) feeding the accountability score (T8).

## 8. Baseline analysis (SYNTHETIC data, SQL in `sql/baseline_kpis.sql`)
**Ghost rates by advance size**

| Advance % | Engagements | Freelancer ghosted % | Client ghosted % |
|---|---|---|---|
| 0 | 332 | 8.4 | 14.5 |
| 20 | 394 | 8.1 | 8.1 |
| 30 | 729 | 12.1 | 8.5 |
| 50 | 767 | 12.6 | 6.9 |
| 100 | 178 | 15.2 | 3.9 |

Bigger advances shift the risk to the client (freelancer ghosting climbs with the advance), while zero advance shifts it to the freelancer. Funding one milestone at a time balances both.

**Failure rate and exposure by number of milestones**

| Milestones | Engagements | Failure % | Avg ₹ stranded per failure |
|---|---|---|---|
| 1 | 1280 | 27.1 | ₹30,960 |
| 2 | 572 | 25.3 | ₹20,532 |
| 3 | 374 | 27.0 | ₹14,429 |
| 4 | 174 | 20.1 | ₹11,898 |

**Written terms**

| Terms | Engagements | Failure % |
|---|---|---|
| Written contract | 884 | 20.9 |
| Chat / verbal only | 1516 | 29.2 |

## 9. Functional requirements
| ID | Area | Requirement | Priority (MoSCoW) | Objective |
|---|---|---|---|---|
| FR-01 | Scope | The system shall let a client and freelancer build a scope of 1-6 milestones, each with deliverables, acceptance criteria, amount and due date. | Must | BO-1, BO-2 |
| FR-02 | Scope | The system shall offer milestone templates per category (web, design, content, video, apps, data, marketing). | Should | BO-1 |
| FR-03 | Scope | Both parties shall e-sign the scope before any milestone can be funded; every later change creates a new signed version. | Must | BO-1, BO-2 |
| FR-04 | Funding | The client shall fund one milestone at a time into the PA partner's escrow via UPI, card or net banking. | Must | BO-3, BO-5 |
| FR-05 | Funding | The freelancer shall see a ‘Funded’ status with amount and timestamp before work on that milestone starts. | Must | BO-2 |
| FR-06 | Funding | Advances above one milestone shall be blocked unless the client opts in with a warning showing the exposure in ₹. | Should | BO-3 |
| FR-07 | Check-ins | The freelancer shall post a check-in (note + optional file) at least every 72 hours while a milestone is funded. | Must | BO-4 |
| FR-08 | Check-ins | The system shall nudge the silent party by app, e-mail and WhatsApp after 72 hours without a check-in or reply. | Must | BO-4 |
| FR-09 | Check-ins | After 5 days of silence the engagement shall be flagged ‘At risk’ to both parties and Trust & Safety. | Must | BO-4 |
| FR-10 | Delivery | The freelancer shall submit a milestone with evidence (files, links, preview URL); submissions are timestamped and hashed. | Must | BO-2 |
| FR-11 | Delivery | The client shall approve, request changes (max 2 rounds per milestone) or open a dispute within 7 days of submission. | Must | BO-2 |
| FR-12 | Release | Funds shall auto-release to the freelancer if the client takes no action 7 days after submission. | Must | BO-2 |
| FR-13 | Release | Funds shall auto-refund to the client if the freelancer is silent for 10 days on a funded milestone with no submission. | Must | BO-1, BO-3 |
| FR-14 | Disputes | Either party shall open a dispute with a reason code and evidence; the funded amount stays frozen until resolved. | Must | BO-1, BO-2 |
| FR-15 | Disputes | Mediators shall resolve with release, refund or a percentage split, with a written decision visible to both. | Must | BO-1, BO-2 |
| FR-16 | Accountability | The system shall compute a 0-100 accountability score per user from on-time check-ins, releases, refunds and dispute outcomes. | Should | BO-1, BO-2 |
| FR-17 | Accountability | Profiles shall show the score band and counts (engagements, on-time %, disputes lost) to the other party before signing. | Should | BO-1 |
| FR-18 | Identity | Users shall complete PAN + bank account (penny-drop) verification before receiving or funding over ₹10,000. | Must | BO-1, BO-2 |
| FR-19 | Finance | The system shall keep a double-entry ledger mapping every fund, release, refund and fee to a milestone and PA reference. | Must | BO-5 |
| FR-20 | Finance | The system shall generate GST-ready invoices and show TDS where applicable on each release. | Could | BO-5 |
| FR-21 | Reporting | Ops shall see a dashboard of ghost rate, at-risk engagements, stranded ₹, dispute ageing and on-platform share. | Should | BO-1..5 |
| FR-22 | Migration | A client paying off-platform shall be able to convert the remaining amount into funded milestones in under 3 minutes. | Could | BO-5 |

## 10. Non-functional requirements
| ID | Category | Requirement | Priority |
|---|---|---|---|
| NFR-01 | Compliance | KeptWord never holds customer funds itself; all money sits in the RBI-authorised PA partner's escrow (S7). | Must |
| NFR-02 | Compliance | Personal data is processed with consent and minimised per the DPDP Act 2023; KYC documents are retained only as long as required. | Must |
| NFR-03 | Security | PII and bank details encrypted at rest (AES-256) and in transit (TLS 1.2+); role-based access for mediators and ops. | Must |
| NFR-04 | Integrity | Ledger and PA statements reconcile daily with zero unexplained differences; release/refund calls are idempotent. | Must |
| NFR-05 | Availability | 99.9% monthly uptime for funding, submission and release APIs. | Must |
| NFR-06 | Performance | Funding and release confirmations shown in < 3 s (p95); dashboards load in < 2 s. | Should |
| NFR-07 | Timeliness | Auto-release and auto-refund jobs run within 15 minutes of the deadline. | Must |
| NFR-08 | Auditability | Every state change (who, what, when, before/after) is written to an append-only audit log kept 8 years. | Must |
| NFR-09 | Accessibility | Web and app flows meet WCAG 2.1 AA; key flows work on 4G and low-end Android. | Should |
| NFR-10 | Localisation | Notifications in English, Hindi and Kannada at launch; amounts in ₹ with Indian digit grouping. | Could |
| NFR-11 | Fairness | Accountability score inputs and formula are documented to users; scores can be appealed. | Should |
| NFR-12 | Scalability | Handles 10x current volume (24,000 engagements/yr) without re-architecture. | Should |

## 11. Business rules
- BR-1: Only one milestone may be funded and open at a time unless the client opts in to a larger advance (FR-06).
- BR-2: Review window 7 days from submission; no action = release (FR-12).
- BR-3: 10 days of freelancer silence on a funded milestone with no submission = refund (FR-13).
- BR-4: Maximum 2 change-request rounds per milestone (FR-11).
- BR-5: Funds under dispute stay frozen in escrow; only a mediator decision can release, refund or split (FR-14, FR-15).

## 12. User stories
| ID | Persona | Story | Acceptance criteria | Requirements | Priority | Points |
|---|---|---|---|---|---|---|
| US-01 | Client | As a client, I want to split a project into milestones so I only risk one milestone's money at a time. | Given a ₹60,000 project, when I add 3 milestones totalling ₹60,000, then I can sign and fund only milestone 1. | FR-01, FR-02, FR-03, FR-04, FR-06 | Must | 5 |
| US-02 | Freelancer | As a freelancer, I want to see that a milestone is funded before I start, so I never work for free. | Given the client funded M1, when I open the engagement, then I see ‘Funded ₹20,000’ with the PA reference and time. | FR-05 | Must | 3 |
| US-03 | Client | As a client, I want to be nudged and then protected when my freelancer stops replying. | Given no check-in for 72 h, then the freelancer is nudged; at 5 days both see ‘At risk’; at 10 days with no submission my M1 is refunded. | FR-07, FR-08, FR-09, FR-13 | Must | 8 |
| US-04 | Freelancer | As a freelancer, I want my payment to release automatically if the client never reviews my work. | Given I submitted M2 with evidence, when 7 days pass with no client action, then funds release and I am notified. | FR-10, FR-12 | Must | 5 |
| US-05 | Client | As a client, I want to request changes a limited number of times so feedback stays fair for both sides. | Given a submission, I can request changes twice; on a third round the only options are approve or dispute. | FR-11 | Must | 3 |
| US-06 | Freelancer | As a freelancer, I want a quick check-in button so staying accountable takes seconds. | Given a funded milestone, when I tap ‘Check in’ with a note, then the 72 h timer resets and the client sees the note. | FR-07 | Must | 2 |
| US-07 | Client | As a client, I want to see a freelancer's accountability record before I sign. | Given a profile, then I see score band, engagements, on-time check-in % and disputes lost. | FR-16, FR-17 | Should | 5 |
| US-08 | Mediator | As a mediator, I want all evidence and the signed scope in one view so I can rule within 10 working days. | Given an open dispute, then I see scope version, check-ins, submissions, chat and can decide release, refund or split. | FR-14, FR-15 | Must | 8 |
| US-09 | Finance | As a finance analyst, I want every rupee tied to a milestone so daily reconciliation with the PA is automatic. | Given yesterday's PA statement, when recon runs, then every line matches a ledger entry or is raised as an exception. | FR-19, NFR-04 | Must | 8 |
| US-10 | Freelancer | As a freelancer, I want GST-ready invoices generated on each release so I don't build them by hand. | Given a release, then a numbered invoice PDF with GSTIN (if any) and TDS line is available. | FR-20 | Could | 3 |
| US-11 | Trust & Safety | As a T&S analyst, I want an at-risk queue so I can step in before money is lost. | Given engagements flagged at risk, then I see them sorted by funded ₹ and days silent, and can contact either party. | FR-09, FR-21 | Should | 5 |
| US-12 | Client | As a client already paying off-platform, I want to move the rest of the project into milestones. | Given an existing chat deal, when I enter the balance and milestones, then both sign and M-next is fundable in < 3 min. | FR-22 | Could | 5 |
| US-13 | Both | As any user, I want identity checks above ₹10,000 so the other party is a real, traceable person. | Given a funding or payout over ₹10,000, then PAN and penny-drop bank checks must pass first. | FR-18 | Must | 5 |
| US-14 | Head of Marketplace | As the sponsor, I want a live KPI view so I know if KeptWord is cutting ghosting. | Then the dashboard shows ghost rates, stranded ₹, detect days, dispute ageing and on-platform share vs baseline. | FR-21 | Should | 5 |

Jira-ready import: `docs/user-stories-jira.csv`.

## 13. Requirements traceability matrix
| Requirement | Area | Priority | Business objective | User stories | Test case | KPI | Status |
|---|---|---|---|---|---|---|---|
| FR-01 | Scope | Must | BO-1, BO-2 | US-01 | TC-01 | Client ghost rate; Dispute resolution time; Freelancer ghost rate; Milestones released on time (North Star); Written-scope coverage | Approved for build |
| FR-02 | Scope | Should | BO-1 | US-01 | TC-02 | Dispute resolution time; Freelancer ghost rate; Milestones released on time (North Star); Written-scope coverage | Backlog |
| FR-03 | Scope | Must | BO-1, BO-2 | US-01 | TC-03 | Client ghost rate; Dispute resolution time; Freelancer ghost rate; Milestones released on time (North Star); Written-scope coverage | Approved for build |
| FR-04 | Funding | Must | BO-3, BO-5 | US-01 | TC-04 | Milestones released on time (North Star); On-platform value share; Stranded ₹ per failure | Approved for build |
| FR-05 | Funding | Must | BO-2 | US-02 | TC-05 | Client ghost rate; Dispute resolution time; Milestones released on time (North Star); Written-scope coverage | Approved for build |
| FR-06 | Funding | Should | BO-3 | US-01 | TC-06 | Milestones released on time (North Star); Stranded ₹ per failure | Backlog |
| FR-07 | Check-ins | Must | BO-4 | US-03, US-06 | TC-07 | Days to detect silence; Milestones released on time (North Star) | Approved for build |
| FR-08 | Check-ins | Must | BO-4 | US-03 | TC-08 | Days to detect silence; Milestones released on time (North Star) | Approved for build |
| FR-09 | Check-ins | Must | BO-4 | US-03, US-11 | TC-09 | Days to detect silence; Milestones released on time (North Star) | Approved for build |
| FR-10 | Delivery | Must | BO-2 | US-04 | TC-10 | Client ghost rate; Dispute resolution time; Milestones released on time (North Star); Written-scope coverage | Approved for build |
| FR-11 | Delivery | Must | BO-2 | US-05 | TC-11 | Client ghost rate; Dispute resolution time; Milestones released on time (North Star); Written-scope coverage | Approved for build |
| FR-12 | Release | Must | BO-2 | US-04 | TC-12 | Client ghost rate; Dispute resolution time; Milestones released on time (North Star); Written-scope coverage | Approved for build |
| FR-13 | Release | Must | BO-1, BO-3 | US-03 | TC-13 | Dispute resolution time; Freelancer ghost rate; Milestones released on time (North Star); Stranded ₹ per failure; Written-scope coverage | Approved for build |
| FR-14 | Disputes | Must | BO-1, BO-2 | US-08 | TC-14 | Client ghost rate; Dispute resolution time; Freelancer ghost rate; Milestones released on time (North Star); Written-scope coverage | Approved for build |
| FR-15 | Disputes | Must | BO-1, BO-2 | US-08 | TC-15 | Client ghost rate; Dispute resolution time; Freelancer ghost rate; Milestones released on time (North Star); Written-scope coverage | Approved for build |
| FR-16 | Accountability | Should | BO-1, BO-2 | US-07 | TC-16 | Client ghost rate; Dispute resolution time; Freelancer ghost rate; Milestones released on time (North Star); Written-scope coverage | Backlog |
| FR-17 | Accountability | Should | BO-1 | US-07 | TC-17 | Dispute resolution time; Freelancer ghost rate; Milestones released on time (North Star); Written-scope coverage | Backlog |
| FR-18 | Identity | Must | BO-1, BO-2 | US-13 | TC-18 | Client ghost rate; Dispute resolution time; Freelancer ghost rate; Milestones released on time (North Star); Written-scope coverage | Approved for build |
| FR-19 | Finance | Must | BO-5 | US-09 | TC-19 | Milestones released on time (North Star); On-platform value share | Approved for build |
| FR-20 | Finance | Could | BO-5 | US-10 | TC-20 | Milestones released on time (North Star); On-platform value share | Backlog |
| FR-21 | Reporting | Should | BO-1, BO-2, BO-3, BO-4, BO-5 | US-11, US-14 | TC-21 | Client ghost rate; Days to detect silence; Dispute resolution time; Freelancer ghost rate; Milestones released on time (North Star); On-platform value share; Stranded ₹ per failure; Written-scope coverage | Backlog |
| FR-22 | Migration | Could | BO-5 | US-12 | TC-22 | Milestones released on time (North Star); On-platform value share | Backlog |
| NFR-01 | Compliance | Must | BO-1..5 (quality) | (non-functional) | NT-01 | Uptime / recon / audit checks | Approved for build |
| NFR-02 | Compliance | Must | BO-1..5 (quality) | (non-functional) | NT-02 | Uptime / recon / audit checks | Approved for build |
| NFR-03 | Security | Must | BO-1..5 (quality) | (non-functional) | NT-03 | Uptime / recon / audit checks | Approved for build |
| NFR-04 | Integrity | Must | BO-1..5 (quality) | US-09 | NT-04 | Uptime / recon / audit checks | Approved for build |
| NFR-05 | Availability | Must | BO-1..5 (quality) | (non-functional) | NT-05 | Uptime / recon / audit checks | Approved for build |
| NFR-06 | Performance | Should | BO-1..5 (quality) | (non-functional) | NT-06 | Uptime / recon / audit checks | Backlog |
| NFR-07 | Timeliness | Must | BO-1..5 (quality) | (non-functional) | NT-07 | Uptime / recon / audit checks | Approved for build |
| NFR-08 | Auditability | Must | BO-1..5 (quality) | (non-functional) | NT-08 | Uptime / recon / audit checks | Approved for build |
| NFR-09 | Accessibility | Should | BO-1..5 (quality) | (non-functional) | NT-09 | Uptime / recon / audit checks | Backlog |
| NFR-10 | Localisation | Could | BO-1..5 (quality) | (non-functional) | NT-10 | Uptime / recon / audit checks | Backlog |
| NFR-11 | Fairness | Should | BO-1..5 (quality) | (non-functional) | NT-11 | Uptime / recon / audit checks | Backlog |
| NFR-12 | Scalability | Should | BO-1..5 (quality) | (non-functional) | NT-12 | Uptime / recon / audit checks | Backlog |

## 14. KPIs and targets
| KPI | Baseline (SYNTHETIC) | Target (2 quarters after launch) | Definition | Objective |
|---|---|---|---|---|
| Freelancer ghost rate | 11.3% | ≤ 4% | % of engagements where the freelancer stops responding after an advance or funded milestone | BO-1 |
| Client ghost rate | 8.4% | ≤ 3% | % of engagements where the client stops responding after delivery | BO-2 |
| Stranded ₹ per failure | ₹21,620 | −60% | Average ₹ unpaid or unrecovered per failed engagement | BO-3 |
| Days to detect silence | 22.9 days | ≤ 5 days | Days from last contact until the problem is visible to the other party / platform | BO-4 |
| On-platform value share | 41.0% | ≥ 75% | % of engagement value paid through funded milestones | BO-5 |
| Written-scope coverage | 36.8% | 100% | % of funded engagements with a signed milestone scope | BO-1, BO-2 |
| Milestones released on time (North Star) | Not measured today | ≥ 90% | % of submitted milestones released (approved or auto) within 7 days | All |
| Dispute resolution time | Not measured today | ≤ 10 working days | Median working days from dispute open to decision | BO-1, BO-2 |

## 15. Risks
| ID | Risk | Likelihood | Mitigation |
|---|---|---|---|
| R1 | Clients refuse to pre-fund and keep paying off-platform | High | Show exposure in ₹ (FR-06); launch with zero client fee on first 3 milestones |
| R2 | Freelancers game check-ins with empty notes | Medium | Score weights submissions & approvals more than check-ins; T&S sampling |
| R3 | Dispute desk overload at launch | Medium | Change-request limit, evidence templates, split suggestions; staff 1 mediator / 400 active engagements |
| R4 | PA partner downtime delays releases | Low | Idempotent retries, status page, NFR-07 alerting; second PA as fallback in phase 2 |
| R5 | Score perceived as unfair | Medium | Published formula + appeals (NFR-11) |

## 16. Assumptions and constraints
- Gigsquare partners with an existing RBI-authorised Payment Aggregator that offers escrow / split settlement; KeptWord does not seek its own licence.
- Baseline numbers come from a SYNTHETIC ledger of 2,400 FY2025-26 engagements modelled on the public survey ranges in Sources; they are illustrative, not real company data.
- Timers (72 h check-in, 7-day review, 10-day silent refund) are starting values to be tuned in pilot; the 7-day review is shorter than Upwork's 14 days (S8) because Indian projects are smaller and faster.
- Out of scope for v1: hourly contracts, international clients and FX, legal recovery of off-platform losses.

## 17. Sources
- **S1** Razorpay Fix My Itch: “Why do freelancers ghost projects after partial payments without accountability systems?” (B2B Services, Itch score 76). <https://razorpay.com/m/fix-my-itch/>
- **S2** NITI Aayog (June 2022), India’s Booming Gig and Platform Economy: 7.7 million gig workers in 2020-21, 23.5 million expected by 2029-30. <https://www.pib.gov.in/PressReleasePage.aspx?PRID=1837277>
- **S3** The Hindu (Jan 2018) on a PayPal survey of 500 Indian freelancers: ~61% have not been paid at least once; many are paid 2-4 weeks after invoicing. <https://www.thehindu.com/business/india-largest-market-for-freelancers/article22406109.ece>
- **S4** Razorpay blog: 58% of freelancers have experienced not getting paid at all for their work. <https://razorpay.com/blog/individual-business-and-freelancers/>
- **S5** Workafy survey of 200 freelancers (2023): ~72% faced payments delayed by months or cancelled. <https://www.linkedin.com/feed/update/urn:li:activity:7042470385287634944>
- **S6** OnEntrepreneur (Sep 2026): India has no statutory advance/milestone payment protection for freelancers; Skynova survey: ~4 in 10 freelancers lost income to an invoice dispute. <https://onentrepreneur.com/what-business-owners-get-wrong-about-freelance-hiring-risk/>
- **S7** RBI Guidelines on Regulation of Payment Aggregators and Payment Gateways (17 Mar 2020): PAs must hold collected funds in an escrow account with a scheduled commercial bank. <https://www.rbi.org.in/scripts/FS_Notification.aspx?Id=11822>
- **S8** Upwork Help: funded fixed-price milestones; the client has 14 days to review submitted work before funds auto-release. <https://support.upwork.com/hc/en-us/articles/211063718-How-payments-for-milestones-and-fixed-price-contracts-work>

---
Prepared by Payaswini N as a Business Analyst portfolio case study. Gigsquare and all engagement data are SYNTHETIC; the market facts above are real and cited.
