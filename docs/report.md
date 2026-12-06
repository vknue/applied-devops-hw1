# Who Decides? Analysing the Dynamics of the Python Enhancement Proposal (PEP) Process

- **Studied Repository:** `https://github.com/python/peps`
- **Pinned Commit:** `11c90dd248b4d144a8ded297c40d14685087730f`

---

## Part 1: Stakeholder Map

### 1.1 Roles and Responsibilities

According to Python's official governance and process documentation—specifically [PEP 1 (PEP Purpose and Guidelines)](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0001.rst), [PEP 13 (Python Language Governance)](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0013.rst), and the [Python Developer's Guide (Changing Python)](https://devguide.python.org/getting-started/generative-ai/) / [PEP Process Guide](https://peps.python.org/pep-0001/)—decision-making and execution are divided across six distinct groups:

1. **PEP Authors (Proposers):** Anyone in the Python community may propose a change ([PEP 1, "What is a PEP?"](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0001.rst#what-is-a-pep)). Authors are responsible for vetting the initial idea on community forums, writing the structured PEP document, building consensus, and updating the draft in response to feedback ([PEP 1, "PEP Workflow"](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0001.rst#pep-workflow)).
2. **PEP Sponsors:** If a PEP author is not already a Python core developer, they must obtain a **Sponsor**—a core developer who champions the proposal, guides the author through project conventions, and ensures the proposal reaches the appropriate decision-making body ([PEP 1, "PEP Sponsors"](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0001.rst#pep-sponsors)).
3. **Decision-Makers (Steering Council, BDFL-Delegates, and Packaging Authority):**
   - **Historically (2000–2018):** Final authority rested with Guido van Rossum as Benevolent Dictator For Life (BDFL) or an appointed **BDFL-Delegate** ([PEP 1, "PEP Review & Resolution"](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0001.rst#pep-review-resolution)).
   - **Current Governance (2019–present):** Following Guido van Rossum's retirement in July 2018, authority was formalized in [PEP 13](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0013.rst#steering-council-mandate). The **Python Steering Council**—a five-person body elected by Python core developers after every feature release—holds ultimate authority to accept or reject PEPs, or to appoint a **PEP-Delegate** (such as the Python Packaging Authority, PyPA, for packaging interoperability PEPs) to make the final decision on its behalf ([PEP 13, "Steering Council Mandate"](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0013.rst#steering-council-mandate); [PEP 1, "PEP Review & Resolution"](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0001.rst#pep-review-resolution)).
4. **PEP Editors:** A small administrative team responsible for numbering PEPs, verifying reStructuredText formatting, checking header metadata, and merging pull requests into `python/peps`, without judging technical merit ([PEP 1, "PEP Editors"](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0001.rst#pep-editors)).
5. **Community Participants & Core Developers (Discussants):** Public technical discussion occurs primarily on the official Python Discourse forum (`discuss.python.org`, specifically the "Ideas" and "PEPs" categories) and historically on `python-ideas` and `python-dev` mailing lists ([PEP 1, "Discussing a PEP"](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0001.rst#discussing-a-pep)). Anyone with an account may critique proposals, though feedback from core developers carries heavy informal weight regarding maintainability.
6. **Implementers:** Often the PEP authors themselves, alongside Python core developers who review and merge the reference implementation into `python/cpython` prior to a feature freeze ([PEP 1, "PEP Workflow"](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0001.rst#pep-workflow)).
7. **Downstream Ecosystem & End Users (Affected Stakeholders):** Application developers, library maintainers, Linux distributions, alternative Python runtimes (PyPy, MicroPython), and educators have no formal vote on PEPs unless they participate in public discussions, yet they bear the migration, compatibility, and tooling costs of accepted changes.

### 1.2 PEP Lifecycle and Statuses

Per [PEP 1, "PEP Types"](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0001.rst#pep-types) and ["PEP Workflow"](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0001.rst#pep-workflow), a proposal progresses from an informal idea on Discourse to a numbered pull request in `python/peps`, undergoes iterative revision and formal Steering Council/Delegate review, and transitions through the following documented statuses:

- **Draft:** Under active discussion and revision; not yet accepted or implemented.
- **Active:** Used for Informational or Process PEPs (such as PEP 1 or PEP 8) that describe ongoing guidelines or governance rather than a one-time code feature, remaining permanently active unless replaced.
- **Accepted:** Formally approved by the Steering Council or PEP-Delegate, awaiting complete implementation and release in a target Python version.
- **Provisional:** Approved and included in a Python release on a trial basis so real-world feedback can be gathered before committing to long-term backwards compatibility.
- **Final:** Approved, fully implemented, and shipped in an official Python release (or reached consensus for Informational/Process PEPs).
- **Rejected:** Formally turned down by the Steering Council, BDFL, or PEP-Delegate; kept in the repository as a historical record so the same idea is not repeatedly re-proposed.
- **Withdrawn:** Retracted by the PEP author(s) themselves before a formal rejection was issued.
- **Deferred:** Postponed indefinitely by the author or decision-makers due to lack of consensus, missing prerequisites, or low priority.
- **Superseded:** Replaced by a newer PEP that obsoletes its specification (e.g., PEP 634 superseding earlier pattern-matching drafts).
- **April Fool!:** Historical legacy status reserved exclusively for humorous joke proposals (specifically PEP 401).

---

## Part 2: The Process in Data

All metrics below were programmatically extracted from `python/peps` at pinned commit `11c90dd248b4d144a8ded297c40d14685087730f` using `src/pep_analysis/analyze.py`.

### 2.1 Data Scope, Cleaning Decisions, and Spot-Checks

- **Records Scanned & Excluded:** The regex `^(peps/)?pep-\d{4}\.(rst|txt)$` matched **748** proposal files at the pinned commit. All **748** files contained valid `PEP` and `Status` RFC-2822 headers (`0` excluded). Non-proposal repository files (`README.rst`, `CONTRIBUTING.rst`, helper scripts, and `docs/`) were excluded by path pattern.
- **Header Cleaning Rules:**
  - *Multi-line headers:* Continuation lines starting with whitespace were unfolded into single strings.
  - *Author normalization:* Email addresses (`<...>`) and parenthetical affiliations (`(...)`) were stripped before splitting on commas, and trailing suffixes (`Jr.`, `Sr.`, `III`) were filtered so co-authors with suffixes were not split into phantom contributors.
  - *Date normalization:* Multiple historical date formats (`%d-%b-%Y`, `%d %b %Y`, `%Y-%m-%d`, `%d-%B-%Y`) were parsed into ISO dates, taking the first date when comma-separated dates appeared. All **631** terminal PEPs (`Final`, `Accepted`, `Rejected`, `Withdrawn`) had valid `Created` dates (`0` missing).
- **Manual Spot-Checks:**
  - **PEP 1** (*PEP Purpose and Guidelines*): Parsed as `Active`, created `2000-06-13`, authors `['Barry Warsaw', 'Jeremy Hylton', 'David Goodger', 'Alyssa Coghlan']` — matches `peps/pep-0001.rst`.
  - **PEP 8** (*Style Guide for Python Code*): Parsed as `Active`, created `2001-07-05`, authors `['Guido van Rossum', 'Barry Warsaw', 'Alyssa Coghlan']` — matches `peps/pep-0008.rst`.
  - **PEP 572** (*Assignment Expressions*): Parsed as `Final`, created `2018-02-28`, authors `['Chris Angelico', 'Tim Peters', 'Guido van Rossum']` — matches `peps/pep-0572.rst`.
  - **PEP 634** (*Structural Pattern Matching: Specification*): Parsed as `Final`, created `2020-09-12`, authors `['Brandt Bucher', 'Guido van Rossum']` — matches `peps/pep-0634.rst`.

### 2.2 Outcomes

Across all **748** PEPs in the repository:

| Status | Count | Share of Total | Category |
| :--- | :---: | :---: | :--- |
| **Final** | 375 | 50.1% | Positive / Shipped |
| **Rejected** | 131 | 17.5% | Negative (Decision-Maker) |
| **Withdrawn** | 75 | 10.0% | Negative (Author) |
| **Draft** | 55 | 7.4% | Open / In Progress |
| **Active** | 38 | 5.1% | Positive / Living Standard |
| **Deferred** | 35 | 4.7% | Stalled / Postponed |
| **Superseded** | 25 | 3.3% | Replaced |
| **Accepted** | 12 | 1.6% | Positive (Awaiting Release) |
| **Provisional** | 1 | 0.1% | Trial Release |
| **April Fool!** | 1 | 0.1% | Historical Joke (PEP 401) |
| **Total** | **748** | **100.0%** | |

- **How often the answer is "no":** Combining formal **Rejections (131)** and author **Withdrawals (75)** yields **206 negative outcomes (27.5% of all PEPs)**, compared to **425 positive outcomes** (`Final` + `Accepted` + `Active`, **56.8%**). Among PEPs that reached a definitive positive or negative resolution (`425 + 206 = 631`), **32.6% ended in rejection or withdrawal**, with formal rejections outnumbering withdrawals nearly 1.75-to-1.

### 2.3 Time to Decision

Using `git log <commit> --follow -p` to locate the first commit introducing a terminal `+Status:` header line (measurable across **68** proposals whose status transition occurred after the `.rst` migration without intermediate rewrites):

| Terminal Status | Measured PEPs | Median Days | Mean Days |
| :--- | :---: | :---: | :---: |
| **Final** | 43 | 118.0 | 179.5 |
| **Withdrawn** | 11 | 122.0 | 249.7 |
| **Rejected** | 6 | 287.5 | 362.5 |
| **Accepted** | 8 | 309.5 | 315.0 |

- **Least Trusted Metric & Methodological Caveat:** Time-to-decision is the **least trustworthy metric** in this analysis for two structural reasons:
  1. *Sample truncation across Git format migrations:* Only **68 of 593** terminal PEPs (`Final`, `Accepted`, `Rejected`, `Withdrawn`) yielded clean `git log --follow -p` status-transition diffs because legacy `.txt` proposals were converted to `.rst` and moved into `peps/` in 2022, breaking patch-level diff tracking across earlier history.
  2. *Decision latency vs. release latency:* A PEP becomes `Accepted` upon governance approval, whereas `Final` requires full CPython implementation and release—meaning `Final` conflates decision time with engineering and release-cycle time.

### 2.4 Participation and Authorship Concentration

- **Distinct Authors:** **372** unique authors appear across **1,167** total authorship slots (an average of **1.56 authors per PEP**).
- **Concentration:** The top **10** most prolific authors account for **311 of 1,167 authorship slots (26.6%)**, meaning just 2.7% of contributors co-authored over a quarter of all proposals:
  1. Alyssa Coghlan (53 PEPs)
  2. Guido van Rossum (50 PEPs)
  3. Barry Warsaw (46 PEPs)
  4. Brett Cannon (35 PEPs)
  5. Victor Stinner (35 PEPs)
  6. Donald Stufft (23 PEPs)
  7. Petr Viktorin (21 PEPs)
  8. Martin von Löwis (17 PEPs)
  9. Steve Dower (16 PEPs)
  10. Łukasz Langa (15 PEPs)
- **New Authors Over Time:** After an initial wave of **84** new authors between 2000 and 2003, newcomer entry slowed to **2–15 new authors per year** between 2004 and 2018. Following the 2019 transition to Steering Council governance and GitHub PR workflows, new author onboarding surged—averaging **19.5 new authors per year** from 2019 to 2025 and peaking at **29 new authors in 2023** and **26 in 2025**.

### 2.5 Change Over Time: The 2019 Governance Shift

Comparing PEPs created under the **BDFL era (pre-2019, n = 479)** against the **Steering Council era (2019–present, n = 269)**:

| Metric | Pre-2019 (BDFL Era) | 2019+ (Steering Council Era) | Shift |
| :--- | :---: | :---: | :--- |
| **Total PEPs Created** | 479 | 269 | 36.0% of all PEPs written in ~8 years |
| **Final + Accepted** | 244 (50.9%) | 143 (53.2%) | +2.3 percentage points |
| **Rejected** | 102 (21.3%) | 29 (10.8%) | **-10.5 percentage points** |
| **Withdrawn** | 56 (11.7%) | 19 (7.1%) | -4.6 percentage points |
| **Deferred** | 32 (6.7%) | 3 (1.1%) | -5.6 percentage points |
| **Draft (Still Open)** | 2 (0.4%) | 53 (19.7%) | Active pipeline |

Formal rejections dropped by half (from **21.3%** pre-2019 to **10.8%** in 2019+), while `Deferred` proposals nearly vanished (**6.7%** down to **1.1%**).

---

## Part 3: Trace One Change — PEP 634 (Structural Pattern Matching)

To verify how the documented process operates in practice, we trace **PEP 634 (Structural Pattern Matching: Specification)**, which introduced the `match`/`case` statement in Python 3.10.

1. **Early Ideation & Pre-PEP Prototype (July–August 2020):**
   - Before PEP 634 existed, the core authors first drafted **PEP 622 (Structural Pattern Matching)** in June 2020 ([PEP 622 document](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0622.rst)), sparking intense community debate on `python-dev` and Discourse ([Python Discourse PEP 622/634 discussion thread](https://discuss.python.org/t/pep-622-structural-pattern-matching/4646)).
   - *Roles:* **Brandt Bucher**, **Guido van Rossum**, **Tobias Kohn**, **Ivan Levkivskyi**, and **Tal Einat** acted as authors and prototype implementers.
2. **Splitting into Formal Specification & Splitting Consensus (September 2020):**
   - Because PEP 622 mixed motivation, tutorial, and specification—and faced competing proposals ([PEP 640](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0640.rst) and [PEP 642](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0642.rst))—the authors superseded PEP 622 by splitting it into PEP 634 (Specification), [PEP 635 (Motivation and Rationale)](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0635.rst), and [PEP 636 (Tutorial)](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0636.rst), submitted on **12 September 2020** ([PEP 634 document](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0634.rst)).
   - *Roles:* **Brandt Bucher** and **Guido van Rossum** (Authors); **PEP Editors** (assigned PEP numbers and merged PRs into `python/peps`).
3. **Formal Decision by the Steering Council (February 2021):**
   - After multi-month public debate on `python-dev` and Discourse, the **Python Steering Council** formally accepted PEPs 634, 635, and 636 (while rejecting competing PEPs 640 and 642) on **8 February 2021** ([PEP 634 Resolution Header](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0634.rst)).
   - *Roles:* **Python Steering Council** (Decision-Maker—notably, Guido van Rossum recused himself from the decision as a co-author).
4. **Implementation in CPython (February–May 2021):**
   - The reference implementation (PEG parser grammar updates, bytecode compiler, and C evaluation loop changes) was tracked under [bpo-42128 / CPython Issue #86294](https://github.com/python/cpython/issues/86294) and merged via [CPython PR #24491](https://github.com/python/cpython/pull/24491) before the Python 3.10 feature freeze.
   - *Roles:* **Brandt Bucher** (Primary Implementer) and **Pablo Galindo Salgado** (Python 3.10 Release Manager & Core Reviewer).
5. **Release to End Users (4 October 2021):**
   - Structural pattern matching shipped to end users in **Python 3.10.0** on **4 October 2021**, documented in [What's New in Python 3.10 — PEP 634](https://docs.python.org/3/whatsnew/3.10.html#pep-634-structural-pattern-matching), transitioning PEP 634's status to `Final`.
   - *Roles:* **Pablo Galindo Salgado** (Release Manager) and the global Python user base (Affected Stakeholders).

### Alignment and Departures from the General Process (Part 1)

- **Matches:** Followed the exact PEP 13 governance rule: the Steering Council evaluated competing PEPs, accepted one, rejected alternatives, and enforced a strict separation between proposal approval (`Accepted`) and release completion (`Final`). Furthermore, co-author Guido van Rossum followed PEP 13 conflict-of-interest norms by stepping back from decision-making.
- **Departs:** Unlike an external contributor needing a core developer Sponsor (PEP 1), PEP 634 was co-authored by Python's creator and core developers, giving it immediate architectural credibility and an already-working CPython fork before formal acceptance. Splitting a single feature across three PEPs (634/635/636) was also an unusual adaptation to manage community pushback.

---

## Part 4: Interpretation

### 4.1 Where Decision-Making Power Actually Sits

Officially, [PEP 1](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0001.rst) presents an open, egalitarian intake funnel where anyone can write a PEP, and [PEP 13](https://github.com/python/peps/blob/11c90dd248b4d144a8ded297c40d14685087730f/peps/pep-0013.rst) vests formal authority in a 5-person elected Steering Council. In practice, empirical data reveals a **two-tier power structure**:

1. **Formal Gatekeeping Power (Steering Council & Delegates):** Sits with the elected council (and PyPA delegates), who exercise binary veto/approval power—accounting for **131 formal rejections** across the project's history (Part 2.2).
2. **Agenda-Setting & Sponsorship Power (Core Developer Inner Circle):** Because non-core authors *must* secure a core developer Sponsor (Part 1.1) and build consensus on Discourse before a PEP even receives a number, senior core developers act as an informal pre-filter. This is reflected in authorship concentration: **10 core developers account for 26.6% of all PEP authorships** (Part 2.4).

### 4.2 Openness in Practice vs. Documentation

The process has become demonstrably **more open at the entry point** since 2019—new authors jumped to **19.5 per year** (peaking at 29 in 2023, Part 2.4)—largely because Discourse and GitHub pull requests lowered the friction of submitting proposals compared to legacy mailing lists. However, **openness to proposing is not openness to deciding**: in the PEP 634 trace (Part 3), hundreds of community commenters voiced opposition to `match`/`case` syntax on Discourse, yet the Steering Council approved the core developers' design because Python operates as a **consensus-informed technocracy**, not a popular vote.

### 4.3 Bottlenecks and Quality Gates

Using course vocabulary, the PEP process operates as a **stage-gated workflow** with two primary bottlenecks:

1. **The Pre-PEP Consensus & Sponsorship Gate (Upstream Bottleneck):** Before a PEP is merged as a `Draft`, authors must survive informal scrutiny on Discourse and recruit a Sponsor. This explains why formal rejection rates dropped from **21.3% (pre-2019) to 10.8% (2019+)** (Part 2.5): weak or unaligned ideas are now filtered out *before* receiving a PEP number rather than lingering in `Deferred` (**6.7% -> 1.1%**) or `Rejected` states.
2. **Implementation Bandwidth & Annual Release Cadence (Downstream Bottleneck):** Under Python's annual release cadence (PEP 602), an `Accepted` PEP cannot reach `Final` until a core developer reviews and merges its CPython implementation before the yearly beta feature freeze—as seen in PEP 634's tight 3-month sprint between February 2021 acceptance and May 2021 feature freeze (Part 3).

### 4.4 Why the Process Changed in 2019 and Whether It Worked

The 2019 governance shift (PEP 13) was triggered by burnout under the single-decision-maker BDFL model—specifically following the contentious 2018 debate over **PEP 572 (Assignment Expressions)**, which led Guido van Rossum to step down. Distributing decision authority across a 5-member elected Steering Council, formalizing the Sponsor requirement, and moving discussions to structured Discourse threads successfully achieved its operational goals: proposal throughput remained high (**269 PEPs in ~8 years**), newcomer authorship expanded significantly (Part 2.4), and deadlocked `Deferred` proposals dropped by more than 80% (Part 2.5).