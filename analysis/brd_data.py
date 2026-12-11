"""Structured content of the KeptWord BRD. Single source for docs/BRD.md, the CSVs, the Excel workbook and the site."""

PRODUCT = "KeptWord"
ORG = "Gigsquare (fictional Indian freelance marketplace; all company data is SYNTHETIC)"

SOURCES = [
    ("S1", "Razorpay Fix My Itch: “Why do freelancers ghost projects after partial payments without accountability systems?” (B2B Services, Itch score 76)", "https://razorpay.com/m/fix-my-itch/"),
    ("S2", "NITI Aayog (June 2022), India’s Booming Gig and Platform Economy: 7.7 million gig workers in 2020-21, 23.5 million expected by 2029-30", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1837277"),
    ("S3", "The Hindu (Jan 2018) on a PayPal survey of 500 Indian freelancers: ~61% have not been paid at least once; many are paid 2-4 weeks after invoicing", "https://www.thehindu.com/business/india-largest-market-for-freelancers/article22406109.ece"),
    ("S4", "Razorpay blog: 58% of freelancers have experienced not getting paid at all for their work", "https://razorpay.com/blog/individual-business-and-freelancers/"),
    ("S5", "Workafy survey of 200 freelancers (2023): ~72% faced payments delayed by months or cancelled", "https://www.linkedin.com/feed/update/urn:li:activity:7042470385287634944"),
    ("S6", "OnEntrepreneur (Sep 2026): India has no statutory advance/milestone payment protection for freelancers; Skynova survey: ~4 in 10 freelancers lost income to an invoice dispute", "https://onentrepreneur.com/what-business-owners-get-wrong-about-freelance-hiring-risk/"),
    ("S7", "RBI Guidelines on Regulation of Payment Aggregators and Payment Gateways (17 Mar 2020): PAs must hold collected funds in an escrow account with a scheduled commercial bank", "https://www.rbi.org.in/scripts/FS_Notification.aspx?Id=11822"),
    ("S8", "Upwork Help: funded fixed-price milestones; the client has 14 days to review submitted work before funds auto-release", "https://support.upwork.com/hc/en-us/articles/211063718-How-payments-for-milestones-and-fixed-price-contracts-work"),
]

PROBLEM = ("On Indian freelance projects, trust runs on a single advance payment and a chat thread. "
           "When a client pays 30-50% up front, some freelancers stop replying (the Fix My Itch question); when a freelancer delivers first, "
           "some clients vanish before the final invoice (58-61% of Indian freelancers have gone unpaid at least once, S3/S4). "
           "Neither side has a neutral place to hold money, a shared definition of “done”, or an early warning that the other side has gone quiet.")

GOALS = [
    ("BO-1", "Cut freelancer ghosting after an advance from 11.3% to ≤ 4% of engagements within 2 quarters of launch"),
    ("BO-2", "Cut client non-payment after delivery from 8.4% to ≤ 3%"),
    ("BO-3", "Reduce money stranded per failed engagement by 60% by capping exposure at one funded milestone"),
    ("BO-4", "Detect a silent counterparty in ≤ 5 days instead of ~23 days"),
    ("BO-5", "Move 75% of engagement value on-platform (from 41%) so it is covered by protection and the take rate"),
]

STAKEHOLDERS = [
    # name, role, interest, influence, what they need, RACI on BRD sign-off
    ("Clients (SMEs, startups, D2C brands)", "Buyer of services", "High", "High", "Pay only for delivered work; a refund path if the freelancer goes silent", "C"),
    ("Freelancers", "Seller of services", "High", "High", "Proof the money exists before starting; guaranteed release on approval or timeout", "C"),
    ("Head of Marketplace (sponsor)", "Owns GMV, take rate and NPS", "High", "High", "Fewer failed projects, more on-platform GMV", "A"),
    ("Trust & Safety", "Fraud, KYC, accountability scores", "High", "Medium", "Signals for silent parties, repeat offenders and collusion", "R"),
    ("Dispute desk (mediators)", "Resolves contested milestones", "High", "Medium", "Evidence in one place, clear SLAs and split rules", "R"),
    ("Finance & Treasury", "Reconciliation, payouts, TDS/GST", "Medium", "High", "Ledger that ties every rupee to a milestone and the PA escrow", "C"),
    ("Payment Aggregator partner (RBI-authorised)", "Holds funds in escrow (S7)", "Medium", "High", "Clear instructions: hold, release, refund, split", "C"),
    ("Legal & Compliance", "Terms, RBI PA rules, DPDP Act 2023", "Medium", "High", "No direct holding of customer funds; consent and data minimisation", "C"),
    ("Customer Support", "Handles tickets today", "Medium", "Low", "Fewer “he stopped replying” tickets; self-serve status", "I"),
    ("Product & Engineering", "Builds KeptWord", "High", "Medium", "Unambiguous FR/NFR, acceptance criteria and priorities", "R"),
]

AS_IS = {
    "lanes": ["Client", "Freelancer", "Gigsquare", "Money"],
    "steps": [
        ("Client", "A1", "Posts a brief in chat; scope lives in messages", "pain"),
        ("Freelancer", "A2", "Quotes a lump sum; 63% work without a written contract", "pain"),
        ("Money", "A3", "Client sends 30-50% advance by UPI / bank, off-platform", "pain"),
        ("Freelancer", "A4", "Works; progress updates are ad hoc", "step"),
        ("Client", "A5", "Freelancer goes quiet → client chases for ~23 days", "pain"),
        ("Gigsquare", "A6", "Support ticket; platform cannot see off-platform money", "pain"),
        ("Freelancer", "A7", "Or: delivers in full → client stops replying before final payment", "pain"),
        ("Money", "A8", "Nothing to refund or release; loss written off", "pain"),
    ],
}

TO_BE = {
    "lanes": ["Client", "Freelancer", "KeptWord", "PA escrow"],
    "steps": [
        ("Client", "T1", "Builds a scope with 2-6 milestones from a template; both sign", "new"),
        ("PA escrow", "T2", "Client funds milestone 1 (only) into PA escrow", "new"),
        ("Freelancer", "T3", "Sees “Funded ✓” and starts; posts check-ins every 72 h", "new"),
        ("KeptWord", "T4", "Silence radar: no check-in in 72 h → nudge; 5 days → at-risk flag", "new"),
        ("Freelancer", "T5", "Submits milestone with evidence (files, links, demo)", "step"),
        ("Client", "T6", "Approves, requests changes (max 2 rounds) or disputes within 7 days", "step"),
        ("PA escrow", "T7", "Release on approval or 7-day timeout; refund if freelancer is silent 10 days", "new"),
        ("KeptWord", "T8", "Updates both accountability scores; next milestone is funded", "new"),
    ],
}

FR = [
    # id, area, requirement, priority (MoSCoW), objective
    ("FR-01", "Scope", "The system shall let a client and freelancer build a scope of 1-6 milestones, each with deliverables, acceptance criteria, amount and due date.", "Must", "BO-1, BO-2"),
    ("FR-02", "Scope", "The system shall offer milestone templates per category (web, design, content, video, apps, data, marketing).", "Should", "BO-1"),
    ("FR-03", "Scope", "Both parties shall e-sign the scope before any milestone can be funded; every later change creates a new signed version.", "Must", "BO-1, BO-2"),
    ("FR-04", "Funding", "The client shall fund one milestone at a time into the PA partner's escrow via UPI, card or net banking.", "Must", "BO-3, BO-5"),
    ("FR-05", "Funding", "The freelancer shall see a ‘Funded’ status with amount and timestamp before work on that milestone starts.", "Must", "BO-2"),
    ("FR-06", "Funding", "Advances above one milestone shall be blocked unless the client opts in with a warning showing the exposure in ₹.", "Should", "BO-3"),
    ("FR-07", "Check-ins", "The freelancer shall post a check-in (note + optional file) at least every 72 hours while a milestone is funded.", "Must", "BO-4"),
    ("FR-08", "Check-ins", "The system shall nudge the silent party by app, e-mail and WhatsApp after 72 hours without a check-in or reply.", "Must", "BO-4"),
    ("FR-09", "Check-ins", "After 5 days of silence the engagement shall be flagged ‘At risk’ to both parties and Trust & Safety.", "Must", "BO-4"),
    ("FR-10", "Delivery", "The freelancer shall submit a milestone with evidence (files, links, preview URL); submissions are timestamped and hashed.", "Must", "BO-2"),
    ("FR-11", "Delivery", "The client shall approve, request changes (max 2 rounds per milestone) or open a dispute within 7 days of submission.", "Must", "BO-2"),
    ("FR-12", "Release", "Funds shall auto-release to the freelancer if the client takes no action 7 days after submission.", "Must", "BO-2"),
    ("FR-13", "Release", "Funds shall auto-refund to the client if the freelancer is silent for 10 days on a funded milestone with no submission.", "Must", "BO-1, BO-3"),
    ("FR-14", "Disputes", "Either party shall open a dispute with a reason code and evidence; the funded amount stays frozen until resolved.", "Must", "BO-1, BO-2"),
    ("FR-15", "Disputes", "Mediators shall resolve with release, refund or a percentage split, with a written decision visible to both.", "Must", "BO-1, BO-2"),
    ("FR-16", "Accountability", "The system shall compute a 0-100 accountability score per user from on-time check-ins, releases, refunds and dispute outcomes.", "Should", "BO-1, BO-2"),
    ("FR-17", "Accountability", "Profiles shall show the score band and counts (engagements, on-time %, disputes lost) to the other party before signing.", "Should", "BO-1"),
    ("FR-18", "Identity", "Users shall complete PAN + bank account (penny-drop) verification before receiving or funding over ₹10,000.", "Must", "BO-1, BO-2"),
    ("FR-19", "Finance", "The system shall keep a double-entry ledger mapping every fund, release, refund and fee to a milestone and PA reference.", "Must", "BO-5"),
    ("FR-20", "Finance", "The system shall generate GST-ready invoices and show TDS where applicable on each release.", "Could", "BO-5"),
    ("FR-21", "Reporting", "Ops shall see a dashboard of ghost rate, at-risk engagements, stranded ₹, dispute ageing and on-platform share.", "Should", "BO-1..5"),
    ("FR-22", "Migration", "A client paying off-platform shall be able to convert the remaining amount into funded milestones in under 3 minutes.", "Could", "BO-5"),
]

NFR = [
    ("NFR-01", "Compliance", "KeptWord never holds customer funds itself; all money sits in the RBI-authorised PA partner's escrow (S7).", "Must"),
    ("NFR-02", "Compliance", "Personal data is processed with consent and minimised per the DPDP Act 2023; KYC documents are retained only as long as required.", "Must"),
    ("NFR-03", "Security", "PII and bank details encrypted at rest (AES-256) and in transit (TLS 1.2+); role-based access for mediators and ops.", "Must"),
    ("NFR-04", "Integrity", "Ledger and PA statements reconcile daily with zero unexplained differences; release/refund calls are idempotent.", "Must"),
    ("NFR-05", "Availability", "99.9% monthly uptime for funding, submission and release APIs.", "Must"),
    ("NFR-06", "Performance", "Funding and release confirmations shown in < 3 s (p95); dashboards load in < 2 s.", "Should"),
    ("NFR-07", "Timeliness", "Auto-release and auto-refund jobs run within 15 minutes of the deadline.", "Must"),
    ("NFR-08", "Auditability", "Every state change (who, what, when, before/after) is written to an append-only audit log kept 8 years.", "Must"),
    ("NFR-09", "Accessibility", "Web and app flows meet WCAG 2.1 AA; key flows work on 4G and low-end Android.", "Should"),
    ("NFR-10", "Localisation", "Notifications in English, Hindi and Kannada at launch; amounts in ₹ with Indian digit grouping.", "Could"),
    ("NFR-11", "Fairness", "Accountability score inputs and formula are documented to users; scores can be appealed.", "Should"),
    ("NFR-12", "Scalability", "Handles 10x current volume (24,000 engagements/yr) without re-architecture.", "Should"),
]

STORIES = [
    # id, persona, story, acceptance criteria (Gherkin, short), FRs, priority, points
    ("US-01", "Client", "As a client, I want to split a project into milestones so I only risk one milestone's money at a time.",
     "Given a ₹60,000 project, when I add 3 milestones totalling ₹60,000, then I can sign and fund only milestone 1.", "FR-01, FR-02, FR-03, FR-04, FR-06", "Must", 5),
    ("US-02", "Freelancer", "As a freelancer, I want to see that a milestone is funded before I start, so I never work for free.",
     "Given the client funded M1, when I open the engagement, then I see ‘Funded ₹20,000’ with the PA reference and time.", "FR-05", "Must", 3),
    ("US-03", "Client", "As a client, I want to be nudged and then protected when my freelancer stops replying.",
     "Given no check-in for 72 h, then the freelancer is nudged; at 5 days both see ‘At risk’; at 10 days with no submission my M1 is refunded.", "FR-07, FR-08, FR-09, FR-13", "Must", 8),
    ("US-04", "Freelancer", "As a freelancer, I want my payment to release automatically if the client never reviews my work.",
     "Given I submitted M2 with evidence, when 7 days pass with no client action, then funds release and I am notified.", "FR-10, FR-12", "Must", 5),
    ("US-05", "Client", "As a client, I want to request changes a limited number of times so feedback stays fair for both sides.",
     "Given a submission, I can request changes twice; on a third round the only options are approve or dispute.", "FR-11", "Must", 3),
    ("US-06", "Freelancer", "As a freelancer, I want a quick check-in button so staying accountable takes seconds.",
     "Given a funded milestone, when I tap ‘Check in’ with a note, then the 72 h timer resets and the client sees the note.", "FR-07", "Must", 2),
    ("US-07", "Client", "As a client, I want to see a freelancer's accountability record before I sign.",
     "Given a profile, then I see score band, engagements, on-time check-in % and disputes lost.", "FR-16, FR-17", "Should", 5),
    ("US-08", "Mediator", "As a mediator, I want all evidence and the signed scope in one view so I can rule within 10 working days.",
     "Given an open dispute, then I see scope version, check-ins, submissions, chat and can decide release, refund or split.", "FR-14, FR-15", "Must", 8),
    ("US-09", "Finance", "As a finance analyst, I want every rupee tied to a milestone so daily reconciliation with the PA is automatic.",
     "Given yesterday's PA statement, when recon runs, then every line matches a ledger entry or is raised as an exception.", "FR-19, NFR-04", "Must", 8),
    ("US-10", "Freelancer", "As a freelancer, I want GST-ready invoices generated on each release so I don't build them by hand.",
     "Given a release, then a numbered invoice PDF with GSTIN (if any) and TDS line is available.", "FR-20", "Could", 3),
    ("US-11", "Trust & Safety", "As a T&S analyst, I want an at-risk queue so I can step in before money is lost.",
     "Given engagements flagged at risk, then I see them sorted by funded ₹ and days silent, and can contact either party.", "FR-09, FR-21", "Should", 5),
    ("US-12", "Client", "As a client already paying off-platform, I want to move the rest of the project into milestones.",
     "Given an existing chat deal, when I enter the balance and milestones, then both sign and M-next is fundable in < 3 min.", "FR-22", "Could", 5),
    ("US-13", "Both", "As any user, I want identity checks above ₹10,000 so the other party is a real, traceable person.",
     "Given a funding or payout over ₹10,000, then PAN and penny-drop bank checks must pass first.", "FR-18", "Must", 5),
    ("US-14", "Head of Marketplace", "As the sponsor, I want a live KPI view so I know if KeptWord is cutting ghosting.",
     "Then the dashboard shows ghost rates, stranded ₹, detect days, dispute ageing and on-platform share vs baseline.", "FR-21", "Should", 5),
]

KPIS = [
    # name, baseline key or value, target, definition, objective
    ("Freelancer ghost rate", "freelancer_ghost_pct", "≤ 4%", "% of engagements where the freelancer stops responding after an advance or funded milestone", "BO-1"),
    ("Client ghost rate", "client_ghost_pct", "≤ 3%", "% of engagements where the client stops responding after delivery", "BO-2"),
    ("Stranded ₹ per failure", "avg_stranded_per_failure", "−60%", "Average ₹ unpaid or unrecovered per failed engagement", "BO-3"),
    ("Days to detect silence", "avg_days_to_detect", "≤ 5 days", "Days from last contact until the problem is visible to the other party / platform", "BO-4"),
    ("On-platform value share", "on_platform_pct", "≥ 75%", "% of engagement value paid through funded milestones", "BO-5"),
    ("Written-scope coverage", "contract_pct", "100%", "% of funded engagements with a signed milestone scope", "BO-1, BO-2"),
    ("Milestones released on time (North Star)", None, "≥ 90%", "% of submitted milestones released (approved or auto) within 7 days", "All"),
    ("Dispute resolution time", None, "≤ 10 working days", "Median working days from dispute open to decision", "BO-1, BO-2"),
]

RISKS = [
    ("R1", "Clients refuse to pre-fund and keep paying off-platform", "High", "Show exposure in ₹ (FR-06); launch with zero client fee on first 3 milestones"),
    ("R2", "Freelancers game check-ins with empty notes", "Medium", "Score weights submissions & approvals more than check-ins; T&S sampling"),
    ("R3", "Dispute desk overload at launch", "Medium", "Change-request limit, evidence templates, split suggestions; staff 1 mediator / 400 active engagements"),
    ("R4", "PA partner downtime delays releases", "Low", "Idempotent retries, status page, NFR-07 alerting; second PA as fallback in phase 2"),
    ("R5", "Score perceived as unfair", "Medium", "Published formula + appeals (NFR-11)"),
]

ASSUMPTIONS = [
    "Gigsquare partners with an existing RBI-authorised Payment Aggregator that offers escrow / split settlement; KeptWord does not seek its own licence.",
    "Baseline numbers come from a SYNTHETIC ledger of 2,400 FY2025-26 engagements modelled on the public survey ranges in Sources; they are illustrative, not real company data.",
    "Timers (72 h check-in, 7-day review, 10-day silent refund) are starting values to be tuned in pilot; the 7-day review is shorter than Upwork's 14 days (S8) because Indian projects are smaller and faster.",
    "Out of scope for v1: hourly contracts, international clients and FX, legal recovery of off-platform losses.",
]
