# Candidate Record & First-Level Screening Utility

A transparent, rule-based Python utility designed to help recruiters run consistent first-level application screening against published role requirements.

> **Disclaimer:** This tool is built strictly to **assist recruiter review** and does not make final hiring decisions.

---

## Problem Statement

Recruiters often receive a high volume of applications and need a reliable, repeatable way to check candidates against minimum job requirements. Manual screening can be time-consuming and inconsistent, while opaque automated filters risk unfairly rejecting qualified applicants due to missing or unformatted data.

This utility solves that by applying **explicit, job-related criteria** deterministically, explaining every screening result, and routing incomplete profiles to a dedicated **Needs Review** list instead of automatically rejecting them.

---

## Key Features

- **Pre-Loaded Dataset:** Includes **32 fictional candidate profiles** (`C001`–`C032`) and **2 configurable role requirement profiles** (`Software Engineer` and `Data Analyst`).
- **Configurable Role Criteria:** Recruiters can add new roles or update minimum qualification, relevant experience, and assessment score thresholds at any time.
- **Transparent Categorization:** Evaluates every candidate into one of three clear categories:
  - `Meets Criteria`
  - `Does Not Meet Criteria`
  - `Needs Review`
- **Fair Handling of Missing Data:** Blank, missing, out-of-range, or unrecognized fields are highlighted (`[MISSING]` / `[CHECK]`) and flagged for manual review rather than treated as automatic failures.
- **Explainable Results:** Generates a clear criteria-gap or missing-field explanation for every candidate.
- **Fast Search:** Search screened candidates by **Candidate ID**, **Applied Role**, or **Screening Category**.
- **Report & Sheet Export:** Generates both a spreadsheet-ready CSV (`screening_sheet.csv`) and a formatted text report (`screening_report.txt`).

---

## Business Rules & Fairness Principles

1. **Job-Related Criteria Only:** Evaluates only explicitly configured fields (Education, Relevant Experience, Assessment Score). No sensitive personal characteristics are stored or inferred.
2. **Deterministic Output:** The same candidate data and role criteria always produce the exact same screening result.
3. **Explainability:** Every record includes a human-readable explanation detailing either why it passed, which criteria were not met, or which fields require verification.

---

## Python Concepts Used

Built with **zero external dependencies** using foundational Python concepts:

- **Data Types & Structures:** Strings, numbers (`int`/`float`), lists, and dictionaries
- **Control Flow:** `if`/`elif`/`else` conditions and `for`/`while` loops
- **Modular Design:** Pure, reusable functions
- **Searching:** Case-insensitive linear search across candidate records
- **File Handling:** Writing formatted `.csv` and `.txt` output files using Python's built-in `open()`

---

## Getting Started

### Prerequisites

- Python 3.x installed on your machine (no third-party packages required).

### Installation & Usage

1. Clone this repository:
   ```bash
   git clone https://github.com/DarkHunter2005/Learn-Depth-Academy/tree/master
   cd Learn-Depth-Academy
   ```

2. Run the program:
   ```bash
   python program.py.py
   ```

3. Use the interactive menu to screen, search, configure, or export:
   ```text
   ==========================================
     CANDIDATE SCREENING UTILITY (RECRUITER)
   ==========================================
   1. View Full Candidate Screening Sheet
   2. View Role-Wise Screening Summary
   3. View Needs Review List
   4. Search Candidates (ID / Role / Category)
   5. Configure Role Requirements
   6. Add New Candidate
   7. Export Screening Sheet (CSV) & Report (TXT)
   8. Exit
   ```

---

## Sample Output

### Role-Wise Screening Summary
```text
--- CONFIGURED ROLE REQUIREMENTS ---
* Software Engineer: Min Education = Bachelors, Min Experience = 2.0 yrs, Min Score = 75.0
* Data Analyst: Min Education = Bachelors, Min Experience = 1.0 yrs, Min Score = 70.0

--- ROLE-WISE SCREENING SUMMARY ---
Role                   | Total  | Meets Criteria  | Does Not Meet  | Needs Review
--------------------------------------------------------------------------------
Software Engineer      | 16     | 6               | 6              | 4
Data Analyst           | 16     | 6               | 6              | 4
```

### Needs Review List
```text
--- NEEDS REVIEW LIST (MISSING / UNVERIFIED FIELDS) ---
- C006 | Sneha Pillai (Software Engineer) -> Highlighted Missing: Education
- C007 | Karthik Rao (Software Engineer) -> Highlighted Missing: Relevant Experience
- C008 | Divya Sharma (Software Engineer) -> Highlighted Missing: Assessment Score
- C016 | Tanvi Shetty (Software Engineer) -> Highlighted Missing: Education, Relevant Experience
```

---

## Project Structure

```text
.
├── candidate_screening.py   # Main Python application
├── README.md                # Project documentation
├── screening_sheet.csv      # Generated upon export (Option 7)
└── screening_report.txt     # Generated upon export (Option 7)
```

---

## Acknowledgments

Built as a structured Python project with guidance from **LEARNDEPTH ACADEMY LLP**.
