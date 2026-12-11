#!/usr/bin/env bash
# Rebuild every artifact: synthetic ledger -> SQL KPIs (SQLite) -> BRD docs, RTM, Jira CSV, workbook -> static site
set -euo pipefail
cd "$(dirname "$0")/analysis"
python3 generate_synthetic.py
python3 baseline_kpis.py
python3 build_docs.py
python3 build_site.py
