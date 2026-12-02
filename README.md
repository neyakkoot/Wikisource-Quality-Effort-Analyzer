# Wikisource Quality & Effort Analyzer
### A Fair Contribution Assessment Tool for Wikisource

**A Language-Aware, Revision-History-Based Tool to Recognize the Real Effort of Wikisource Contributors**

---

கோலேப் - https://colab.research.google.com/drive/1osESYsyNqs6fLgkJmhcu35TbpixAFsSz#scrollTo=CX97CKmBXc2-

## 1. Project Overview

The **Wikisource Quality & Effort Analyzer** is a Python-based analytical tool designed to measure and recognize the actual effort and quality of contributions made by Wikisource editors.

Traditional contribution assessment methods often rely on the final ProofreadPage status colours, such as Yellow (Proofread) and Green (Validated). However, these colours do not accurately represent the individual effort invested by each contributor.

For example, one contributor may spend considerable time correcting 90% of OCR errors, while another contributor makes a few final corrections and changes the page status to Green. In such cases, the final contributor may receive disproportionate recognition.

This project aims to address this issue by analyzing **revision histories, text differences (Diffs), word corrections, OCR improvements, and formatting changes** rather than relying on page-status colours.

### Core Principle

**Recognize the contributor's actual work, not merely the final colour of the page.**

---

## 2. Project Objectives

- Measure the actual proofreading effort of individual Wikisource contributors.
- Identify Tamil words corrected by joining incorrectly separated words.
- Analyse OCR errors and character-level corrections.
- Evaluate meaningful Wiki formatting and structural improvements.
- Attribute each revision to the contributor who performed it.
- Prevent disproportionate credit based on the final page status.
- Generate transparent contributor statistics and leaderboards.
- Support multiple Wikisource language editions in future versions.

---

## 3. System Architecture

The tool consists of three major components.

### 3.1 Data Fetching Module

The MediaWiki API is used to retrieve revision histories directly from Wikisource.

Data collected includes:

- Page title and page ID.
- Revision ID and parent revision ID.
- Contributor username.
- Revision timestamp.
- Previous and current page content.
- Edit summary and revision metadata.
- ProofreadPage status changes.

The tool will support two modes:

1. **Page-based Analysis:** Analyse the revision history of an individual Wikisource page.
2. **User-based Analysis:** Analyse the contributions made by a particular contributor.

### 3.2 Effort Analysis Engine

The analysis engine compares the previous revision (Parent Revision) with the current revision (Current Revision).

The following parameters are considered:

| Contribution Type | Assessment |
|---|---|
| Word Joining | Identifying and correcting incorrectly separated Tamil words |
| OCR Correction | Correcting OCR-generated errors |
| Character Correction | Repairing incorrect or damaged characters |
| Wiki Formatting | Improving headings, paragraphs, templates and tags |
| Validation | Recording proofreading and validation activity separately |

**Important:** Page status changes do not automatically transfer credit for previous contributors' work. Validation activity is recorded separately from textual improvement.

### 3.3 Dashboard and Reporting

The Streamlit-based dashboard will provide:

- Contributor-wise effort analysis.
- Page-wise revision history.
- Word-joining statistics.
- OCR and character correction statistics.
- Formatting improvement statistics.
- Contributor rankings.
- CSV and Excel report generation.

---

## 4. Initial Scoring Framework

The initial prototype uses the following illustrative scoring weights.

| Assessment Criteria | Proposed Points |
|---|---:|
| Tamil Word Joining | 5 points per candidate |
| Character / OCR Correction | 1 point per changed character/token |
| Wiki Formatting | 2 points per meaningful improvement |
| Page Creation | To be evaluated separately |
| Proofread / Validation Status | Recorded separately; no automatic textual-effort bonus |

The scoring system will be refined through practical testing and expert evaluation.

The system will also distinguish between detected changes and verified corrections. Automated word-joining detection alone cannot guarantee linguistic correctness.

---

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| MediaWiki API | Fetching Wikisource revision data |
| Requests | API communication |
| Diff / SequenceMatcher | Comparing revisions |
| Regular Expressions | Tamil text pattern detection |
| Pandas | Data processing and reporting |
| Streamlit | Interactive dashboard |
| CSV / Excel | Exporting assessment reports |
| GitHub | Source code management |

---

## 6. Project Structure

```text
Wikisource-Quality-Effort-Analyzer/
│
├── README.md
├── pyproject.toml
├── .gitignore
│
├── src/
│   └── wikisource_effort/
│       ├── __init__.py
│       ├── scoring.py
│       └── cli.py
│
├── tests/
│   └── test_scoring.py
│
├── docs/
│   └── SCORING.md
│
└── examples/
    └── tamil_revision.json
```

---

## 7. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/neyakkoot/Wikisource-Quality-Effort-Analyzer.git

cd Wikisource-Quality-Effort-Analyzer
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -e ".[dev]"
```

### Step 4: Run Tests

```bash
pytest
```

### Step 5: Run the Initial Prototype

```bash
python -m wikisource_effort.cli examples/tamil_revision.json
```

---

## 8. Development Roadmap

### Phase 1 – Core Assessment Engine
- Develop revision comparison algorithms.
- Identify word-joining corrections.
- Analyse character and OCR corrections.
- Calculate transparent effort scores.

### Phase 2 – MediaWiki API Integration
- Retrieve live Wikisource page histories.
- Fetch parent and current revisions.
- Identify individual contributors.
- Analyse multiple revisions chronologically.

### Phase 3 – Streamlit Dashboard
- Develop contributor-wise dashboards.
- Display revision-level assessment.
- Generate leaderboards.
- Export CSV and Excel reports.

### Phase 4 – Full Book Analysis
- Support Index namespace pages.
- Retrieve all associated Page namespace pages.
- Analyse contributions across entire books.
- Generate book-wise and contributor-wise reports.

### Phase 5 – Tamil Language Intelligence
- Integrate Tamil linguistic rules.
- Improve word-joining detection.
- Identify common OCR error patterns.
- Validate corrections using Tamil lexical and grammatical resources.

### Phase 6 – Global Wikimedia Deployment
- Extend support to other Wikisource language editions.
- Develop multilingual assessment modules.
- Deploy through Wikimedia Toolforge.
- Make the tool accessible to the global Wikisource community.

---

## 9. Fairness, Transparency and Limitations

The primary objective is to recognize genuine editorial contributions.

The tool follows these principles:

1. Final page colour must not determine contributor rankings.
2. Every revision must be attributed to its actual editor.
3. Reverted and duplicated changes must not inflate scores.
4. Meaningful linguistic corrections must receive appropriate recognition.
5. Time intervals between edits must not be treated as actual working hours.
6. Automated assessment results must remain transparent and open to community review.

The initial scoring algorithm is experimental. Before using it for competitions, awards or official contributor rankings, its accuracy must be evaluated against human-reviewed revision samples.

---

## 10. Expected Outcomes

- Fair recognition of Wikisource proofreading contributors.
- Accurate measurement of individual editorial improvements.
- Better understanding of OCR correction efforts.
- Transparent and evidence-based contribution assessment.
- Improved participation in Wikisource community projects.
- A reusable framework for multilingual Wikisource communities.

---

## 11. Project Information

**Project Name:** Wikisource Quality & Effort Analyzer

**Programming Language:** Python

**Primary Language Support:** Tamil

**Target Platform:** Tamil Wikisource and other Wikisource editions

**Repository:** https://github.com/neyakkoot/Wikisource-Quality-Effort-Analyzer

**Project Status:** Initial Prototype Development

**License:** MIT License

---

### Recognize the Work Behind Every Page!

**Every correction matters. Every contributor's effort deserves recognition.**

This project aims to build a fair, transparent and language-aware system that values the actual work of Wikisource contributors rather than the final status colour of a page.
