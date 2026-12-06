# Who Decides? Empirical Analysis of the Python Enhancement Proposal (PEP) Process

An observational, reproducible repository analysis of how the Python language community proposes, debates, approves, and ships changes through Python Enhancement Proposals (`python/peps`).

## Summary of Key Findings

- **Scale & Outcomes:** Across all **748** PEPs at pinned commit `11c90dd248b4d144a8ded297c40d14685087730f`, **375 (50.1%)** reached `Final` status, **131 (17.5%)** were formally `Rejected`, and **75 (10.0%)** were `Withdrawn` by their authors—meaning **32.6%** of resolved proposals ended in rejection or withdrawal.
- **Participation Concentration:** **372** distinct authors account for **1,167** authorship slots, with the top **10** contributors (led by Alyssa Coghlan with 53 PEPs and Guido van Rossum with 50) accounting for **26.6%** of all authorships.
- **Impact of the 2019 Steering Council Shift (PEP 13):** Comparing pre-2019 PEPs (`n = 479`) against 2019+ PEPs (`n = 269`), formal rejections fell by half (**21.3% → 10.8%**) and `Deferred` proposals dropped from **6.7% to 1.1%**, while annual new author onboarding increased to an average of **19.5 new authors/year** (2019–2025).

Read the complete four-part analysis in [`docs/report.md`](docs/report.md).

## Pinned Target Snapshot

- **Studied Repository:** `https://github.com/python/peps`
- **Pinned Commit Hash:** `11c90dd248b4d144a8ded297c40d14685087730f`

## Required Toolchain

Tested on **Debian GNU/Linux 12 (bookworm)** (`python:3.13-slim` container) with the following exact tools:

- **Python:** `3.13.1` (adjust to match your container's `python --version`)
- **uv:** `0.5.11` (adjust to match your `uv --version`; pins `ruff==0.8.2` via `uv.lock`)
- **Git:** `2.39.5` (adjust to match your container's `git --version`)

## Repository Structure

```text
.
├── README.md                 # Project overview, findings summary, and run instructions
├── LICENSE                   # MIT License
├── pyproject.toml            # Project metadata and Ruff linter/formatter rules
├── uv.lock                   # Locked development dependency versions
├── .gitignore                # Excludes cloned dataset, virtualenvs, and generated outputs
├── .gitattributes            # Enforces LF line endings across platforms
├── .editorconfig             # Repository formatting standards
├── src/
│   └── pep_analysis/
│       ├── __init__.py
│       └── analyze.py        # Extracts and analyses PEP metadata and Git history at pinned commit
└── docs/
    ├── report.md             # Full analysis report (Parts 1–4)
    ├── worklog.md            # Chronological step-by-step work log
    └── links.md              # All external URLs and permalinks with access dates