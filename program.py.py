# =============================================================================
# Candidate Record & First-Level Screening Utility
# Permitted concepts: Strings, numbers, lists, dictionaries, conditions,
#                     loops, functions, searching, and file handling.
# Note: Assists recruiter review; does not make final hiring decisions.
# =============================================================================

# Ordered education hierarchy for transparent qualification comparison
EDUCATION_LEVELS = {
    "High School": 1,
    "Diploma": 2,
    "Bachelors": 3,
    "Masters": 4,
    "PhD": 5,
}


def get_initial_role_requirements():
    """Return two default role requirement profiles."""
    return {
        "Software Engineer": {
            "min_education": "Bachelors",
            "min_experience": 2.0,
            "min_score": 75.0,
        },
        "Data Analyst": {
            "min_education": "Bachelors",
            "min_experience": 1.0,
            "min_score": 70.0,
        },
    }


def get_initial_candidates():
    """Return 32 fictional candidate profiles using only job-related fields."""
    return [
        # --- Software Engineer Applicants (16) ---
        {"id": "C001", "name": "Aarav Nair", "role": "Software Engineer", "education": "Bachelors", "experience": 3.5, "score": 84},
        {"id": "C002", "name": "Meera Iyer", "role": "Software Engineer", "education": "Masters", "experience": 4.0, "score": 91},
        {"id": "C003", "name": "Rohan Kulkarni", "role": "Software Engineer", "education": "Diploma", "experience": 3.0, "score": 80},
        {"id": "C004", "name": "Ananya Menon", "role": "Software Engineer", "education": "Bachelors", "experience": 1.0, "score": 78},
        {"id": "C005", "name": "Vikram Desai", "role": "Software Engineer", "education": "Bachelors", "experience": 2.5, "score": 68},
        {"id": "C006", "name": "Sneha Pillai", "role": "Software Engineer", "education": "", "experience": 3.0, "score": 82},
        {"id": "C007", "name": "Karthik Rao", "role": "Software Engineer", "education": "Bachelors", "experience": None, "score": 79},
        {"id": "C008", "name": "Divya Sharma", "role": "Software Engineer", "education": "Masters", "experience": 5.0, "score": None},
        {"id": "C009", "name": "Siddharth Verma", "role": "Software Engineer", "education": "PhD", "experience": 2.0, "score": 75},
        {"id": "C010", "name": "Neha Joshi", "role": "Software Engineer", "education": "High School", "experience": 0.5, "score": 60},
        {"id": "C011", "name": "Arjun Mehta", "role": "Software Engineer", "education": "Bachelors", "experience": 2.0, "score": 88},
        {"id": "C012", "name": "Pooja Bhat", "role": "Software Engineer", "education": "Bachelors", "experience": 1.5, "score": 70},
        {"id": "C013", "name": "Rahul Krishnan", "role": "Software Engineer", "education": "Masters", "experience": 2.2, "score": 76},
        {"id": "C014", "name": "Ishita Bose", "role": "Software Engineer", "education": "Bachelors", "experience": 4.5, "score": 95},
        {"id": "C015", "name": "Nikhil Thomas", "role": "Software Engineer", "education": "Diploma", "experience": 1.0, "score": 85},
        {"id": "C016", "name": "Tanvi Shetty", "role": "Software Engineer", "education": None, "experience": None, "score": 81},

        # --- Data Analyst Applicants (16) ---
        {"id": "C017", "name": "Pranav Kapoor", "role": "Data Analyst", "education": "Bachelors", "experience": 2.0, "score": 79},
        {"id": "C018", "name": "Kavya Reddy", "role": "Data Analyst", "education": "Masters", "experience": 3.0, "score": 88},
        {"id": "C019", "name": "Aditya Sen", "role": "Data Analyst", "education": "Diploma", "experience": 2.5, "score": 74},
        {"id": "C020", "name": "Ritika Das", "role": "Data Analyst", "education": "Bachelors", "experience": 0.5, "score": 76},
        {"id": "C021", "name": "Manish Tiwari", "role": "Data Analyst", "education": "Bachelors", "experience": 1.5, "score": 64},
        {"id": "C022", "name": "Shreya Ghosh", "role": "Data Analyst", "education": "", "experience": 2.0, "score": 72},
        {"id": "C023", "name": "Deepak Malhotra", "role": "Data Analyst", "education": "Bachelors", "experience": None, "score": 75},
        {"id": "C024", "name": "Nandini Varma", "role": "Data Analyst", "education": "Masters", "experience": 1.0, "score": None},
        {"id": "C025", "name": "Harshvardhan Roy", "role": "Data Analyst", "education": "Bachelors", "experience": 1.0, "score": 70},
        {"id": "C026", "name": "Riya Chatterjee", "role": "Data Analyst", "education": "High School", "experience": 0.0, "score": 55},
        {"id": "C027", "name": "Varun George", "role": "Data Analyst", "education": "PhD", "experience": 4.0, "score": 93},
        {"id": "C028", "name": "Lakshmi Menon", "role": "Data Analyst", "education": "Bachelors", "experience": 0.8, "score": 68},
        {"id": "C029", "name": "Akash Saxena", "role": "Data Analyst", "education": "Masters", "experience": 2.5, "score": 83},
        {"id": "C030", "name": "Bhavna Kulkarni", "role": "Data Analyst", "education": "Bachelors", "experience": 3.2, "score": 71},
        {"id": "C031", "name": "Gaurav Mishra", "role": "Data Analyst", "education": "Bachelors", "experience": 1.2, "score": 69},
        {"id": "C032", "name": "Swati Chawla", "role": "Data Analyst", "education": "Bachelors", "experience": 2.0, "score": ""},
    ]


def normalize_education(value):
    """Match an education string against EDUCATION_LEVELS (case-insensitive)."""
    if value is None:
        return None
    cleaned = str(value).strip().lower()
    if cleaned == "":
        return None
    for level_name in EDUCATION_LEVELS:
        if level_name.lower() == cleaned:
            return level_name
    return "UNRECOGNIZED"


def parse_number(value):
    """Safely parse a numeric field; return None if missing or invalid."""
    if value is None:
        return None
    if type(value) is int or type(value) is float:
        return float(value)
    text = str(value).strip()
    if text == "":
        return None
    # Validate numeric format without relying on exceptions for flow control
    try:
        return float(text)
    except ValueError:
        return None


def evaluate_candidate(candidate, role_requirements):
    """
    Deterministically evaluate one candidate against configured role criteria.
    Missing or invalid fields trigger 'Needs Review' instead of automatic failure.
    """
    missing_fields = []
    criteria_gaps = []

    cand_id = str(candidate.get("id", "")).strip()
    name = str(candidate.get("name", "")).strip()
    role = str(candidate.get("role", "")).strip()

    if name == "":
        missing_fields.append("Name")
    if role == "":
        missing_fields.append("Applied Role")

    # Check whether the applied role has configured requirements
    if role not in role_requirements:
        if role != "":
            missing_fields.append("Role Criteria (Role '" + role + "' not configured)")
        category = "Needs Review"
        explanation = "Missing/unconfigured data: " + "; ".join(missing_fields)
        return {
            "id": cand_id,
            "name": name if name != "" else "[MISSING]",
            "role": role if role != "" else "[MISSING]",
            "education": candidate.get("education") if candidate.get("education") not in (None, "") else "[MISSING]",
            "experience": candidate.get("experience") if candidate.get("experience") not in (None, "") else "[MISSING]",
            "score": candidate.get("score") if candidate.get("score") not in (None, "") else "[MISSING]",
            "category": category,
            "missing_fields": missing_fields,
            "criteria_gaps": criteria_gaps,
            "explanation": explanation,
        }

    req = role_requirements[role]
    req_edu = req["min_education"]
    req_exp = req["min_experience"]
    req_score = req["min_score"]

    # 1. Check Education
    edu_norm = normalize_education(candidate.get("education"))
    if edu_norm is None:
        missing_fields.append("Education")
        edu_display = "[MISSING]"
    elif edu_norm == "UNRECOGNIZED":
        missing_fields.append("Education (unrecognized value: '" + str(candidate.get("education")) + "')")
        edu_display = str(candidate.get("education")) + " [CHECK]"
    else:
        edu_display = edu_norm
        if EDUCATION_LEVELS[edu_norm] < EDUCATION_LEVELS[req_edu]:
            criteria_gaps.append(
                "Education below minimum (" + edu_norm + " vs required " + req_edu + ")"
            )

    # 2. Check Relevant Experience
    exp_val = parse_number(candidate.get("experience"))
    if exp_val is None or exp_val < 0:
        missing_fields.append("Relevant Experience")
        exp_display = "[MISSING]"
    else:
        exp_display = str(exp_val) + " yrs"
        if exp_val < req_exp:
            criteria_gaps.append(
                "Experience below minimum (" + str(exp_val) + " yrs vs required " + str(req_exp) + " yrs)"
            )

    # 3. Check Assessment Score
    score_val = parse_number(candidate.get("score"))
    if score_val is None or score_val < 0 or score_val > 100:
        missing_fields.append("Assessment Score")
        score_display = "[MISSING]"
    else:
        score_display = str(score_val)
        if score_val < req_score:
            criteria_gaps.append(
                "Assessment score below minimum (" + str(score_val) + " vs required " + str(req_score) + ")"
            )

    # Determine final screening category
    if len(missing_fields) > 0:
        category = "Needs Review"
    elif len(criteria_gaps) > 0:
        category = "Does Not Meet Criteria"
    else:
        category = "Meets Criteria"

    # Build transparent, explainable summary
    explanation_parts = []
    if len(missing_fields) > 0:
        explanation_parts.append("Missing/Check: " + ", ".join(missing_fields))
    if len(criteria_gaps) > 0:
        explanation_parts.append("Gaps: " + "; ".join(criteria_gaps))
    if len(explanation_parts) == 0:
        explanation = "Meets all configured role criteria."
    else:
        explanation = " | ".join(explanation_parts)

    return {
        "id": cand_id,
        "name": name if name != "" else "[MISSING]",
        "role": role,
        "education": edu_display,
        "experience": exp_display,
        "score": score_display,
        "category": category,
        "missing_fields": missing_fields,
        "criteria_gaps": criteria_gaps,
        "explanation": explanation,
    }


def screen_all_candidates(candidates, role_requirements):
    """Screen every candidate and return a list of evaluation records."""
    results = []
    for candidate in candidates:
        results.append(evaluate_candidate(candidate, role_requirements))
    return results


def search_candidates(results, search_field, query):
    """Search screened candidates by 'id', 'role', or 'category' (case-insensitive)."""
    matches = []
    q = query.strip().lower()
    for record in results:
        field_value = str(record.get(search_field, "")).lower()
        if search_field == "id":
            if field_value == q:
                matches.append(record)
        else:
            if q in field_value:
                matches.append(record)
    return matches


def generate_role_summary(results):
    """Compute role-wise candidate counts by screening category."""
    summary = {}
    for record in results:
        role = record["role"]
        category = record["category"]
        if role not in summary:
            summary[role] = {
                "Total": 0,
                "Meets Criteria": 0,
                "Does Not Meet Criteria": 0,
                "Needs Review": 0,
            }
        summary[role]["Total"] = summary[role]["Total"] + 1
        summary[role][category] = summary[role][category] + 1
    return summary


def get_needs_review_list(results):
    """Return all applications categorized as Needs Review."""
    review_list = []
    for record in results:
        if record["category"] == "Needs Review":
            review_list.append(record)
    return review_list


def display_screening_sheet(results):
    """Print the formatted candidate screening sheet."""
    if len(results) == 0:
        print("\nNo matching candidates found.")
        return

    header = (
        f"{'ID':<6} | {'Name':<18} | {'Role':<18} | {'Education':<11} | "
        f"{'Exp':<9} | {'Score':<9} | {'Category':<22} | Explanation"
    )
    print("\n" + "=" * len(header))
    print(header)
    print("-" * len(header))
    for r in results:
        print(
            f"{r['id']:<6} | {r['name']:<18} | {r['role']:<18} | {r['education']:<11} | "
            f"{r['experience']:<9} | {r['score']:<9} | {r['category']:<22} | {r['explanation']}"
        )
    print("=" * len(header))


def display_role_summary(summary, role_requirements):
    """Print configured role criteria and role-wise candidate counts."""
    print("\n--- CONFIGURED ROLE REQUIREMENTS ---")
    for role_name, req in role_requirements.items():
        print(
            f"* {role_name}: Min Education = {req['min_education']}, "
            f"Min Experience = {req['min_experience']} yrs, "
            f"Min Score = {req['min_score']}"
        )

    print("\n--- ROLE-WISE SCREENING SUMMARY ---")
    print(
        f"{'Role':<22} | {'Total':<6} | {'Meets Criteria':<15} | "
        f"{'Does Not Meet':<14} | {'Needs Review':<12}"
    )
    print("-" * 80)
    for role_name, counts in summary.items():
        print(
            f"{role_name:<22} | {counts['Total']:<6} | {counts['Meets Criteria']:<15} | "
            f"{counts['Does Not Meet Criteria']:<14} | {counts['Needs Review']:<12}"
        )


def display_needs_review(review_list):
    """Print the dedicated Needs Review list with highlighted missing fields."""
    print("\n--- NEEDS REVIEW LIST (MISSING / UNVERIFIED FIELDS) ---")
    if len(review_list) == 0:
        print("No applications currently require manual review for missing data.")
        return
    for r in review_list:
        missing_str = ", ".join(r["missing_fields"])
        print(f"- {r['id']} | {r['name']} ({r['role']}) -> Highlighted Missing: {missing_str}")
        if len(r["criteria_gaps"]) > 0:
            print("    Additional Note: " + "; ".join(r["criteria_gaps"]))


def csv_escape(text):
    """Wrap text in double quotes and escape internal quotes for valid CSV."""
    cleaned = str(text).replace('"', '""')
    return '"' + cleaned + '"'


def export_reports(results, summary, role_requirements, csv_filename="screening_sheet.csv", txt_filename="screening_report.txt"):
    """Write the candidate screening sheet (CSV) and full recruiter report (TXT)."""
    # 1. Export CSV Screening Sheet
    with open(csv_filename, "w", encoding="utf-8") as csv_file:
        csv_file.write("Candidate ID,Name,Applied Role,Education,Experience,Assessment Score,Category,Explanation\n")
        for r in results:
            row = [
                csv_escape(r["id"]),
                csv_escape(r["name"]),
                csv_escape(r["role"]),
                csv_escape(r["education"]),
                csv_escape(r["experience"]),
                csv_escape(r["score"]),
                csv_escape(r["category"]),
                csv_escape(r["explanation"]),
            ]
            csv_file.write(",".join(row) + "\n")

    # 2. Export Full Text Report
    review_list = get_needs_review_list(results)
    with open(txt_filename, "w", encoding="utf-8") as report_file:
        report_file.write("FIRST-LEVEL CANDIDATE SCREENING REPORT\n")
        report_file.write("Note: This report assists recruiter review and is not a final hiring decision.\n")
        report_file.write("=" * 80 + "\n\n")

        report_file.write("1. CONFIGURED ROLE CRITERIA\n")
        for role_name, req in role_requirements.items():
            report_file.write(
                f"   - {role_name}: Min Education={req['min_education']}, "
                f"Min Experience={req['min_experience']} yrs, Min Score={req['min_score']}\n"
            )

        report_file.write("\n2. ROLE-WISE CANDIDATE COUNTS\n")
        for role_name, counts in summary.items():
            report_file.write(
                f"   - {role_name}: Total={counts['Total']}, "
                f"Meets Criteria={counts['Meets Criteria']}, "
                f"Does Not Meet Criteria={counts['Does Not Meet Criteria']}, "
                f"Needs Review={counts['Needs Review']}\n"
            )

        report_file.write("\n3. NEEDS REVIEW LIST\n")
        if len(review_list) == 0:
            report_file.write("   None\n")
        else:
            for r in review_list:
                report_file.write(
                    f"   - {r['id']} | {r['name']} ({r['role']}) | "
                    f"Missing: {', '.join(r['missing_fields'])}\n"
                )

        report_file.write("\n4. CANDIDATE SCREENING SHEET & CRITERIA-GAP EXPLANATIONS\n")
        for r in results:
            report_file.write(
                f"   {r['id']} | {r['name']} | {r['role']} | "
                f"Edu: {r['education']} | Exp: {r['experience']} | Score: {r['score']} | "
                f"[{r['category']}] -> {r['explanation']}\n"
            )

    print(f"\nExported screening sheet to '{csv_filename}' and full report to '{txt_filename}'.")


def configure_role_interactive(role_requirements):
    """Allow recruiters to add a new role or update minimum criteria for an existing role."""
    print("\n--- CONFIGURE ROLE REQUIREMENTS ---")
    print("Existing roles:", ", ".join(role_requirements.keys()))
    role_name = input("Enter role name to add or update: ").strip()
    if role_name == "":
        print("Role name cannot be empty.")
        return

    print("Valid education levels:", ", ".join(EDUCATION_LEVELS.keys()))
    edu_input = input("Minimum education: ").strip()
    edu_norm = normalize_education(edu_input)
    if edu_norm is None or edu_norm == "UNRECOGNIZED":
        print("Invalid education level. Update cancelled.")
        return

    exp_val = parse_number(input("Minimum relevant experience (years): "))
    if exp_val is None or exp_val < 0:
        print("Invalid experience value. Update cancelled.")
        return

    score_val = parse_number(input("Minimum assessment score (0-100): "))
    if score_val is None or score_val < 0 or score_val > 100:
        print("Invalid score value. Update cancelled.")
        return

    role_requirements[role_name] = {
        "min_education": edu_norm,
        "min_experience": exp_val,
        "min_score": score_val,
    }
    print(f"Updated criteria for '{role_name}'.")


def add_candidate_interactive(candidates):
    """Allow recruiters to add a new candidate record (blank entries allowed for Needs Review)."""
    print("\n--- ADD NEW CANDIDATE ---")
    cand_id = input("Candidate ID (e.g., C033): ").strip()
    if cand_id == "":
        print("Candidate ID is required.")
        return
    for existing in candidates:
        if existing["id"].lower() == cand_id.lower():
            print("A candidate with that ID already exists.")
            return

    name = input("Candidate Name: ").strip()
    role = input("Applied Role: ").strip()
    education = input("Education (High School/Diploma/Bachelors/Masters/PhD, or leave blank): ").strip()
    experience = input("Relevant Experience in years (or leave blank): ").strip()
    score = input("Assessment Score 0-100 (or leave blank): ").strip()

    candidates.append({
        "id": cand_id,
        "name": name,
        "role": role,
        "education": education,
        "experience": experience,
        "score": score,
    })
    print(f"Added candidate {cand_id}.")


def search_menu_interactive(results):
    """Interactive search by ID, Role, or Screening Category."""
    print("\nSearch by:")
    print("1. Candidate ID")
    print("2. Applied Role")
    print("3. Screening Category (Meets Criteria / Does Not Meet Criteria / Needs Review)")
    choice = input("Choose option (1-3): ").strip()

    if choice == "1":
        query = input("Enter Candidate ID (e.g., C005): ")
        matches = search_candidates(results, "id", query)
    elif choice == "2":
        query = input("Enter Role name (e.g., Data Analyst): ")
        matches = search_candidates(results, "role", query)
    elif choice == "3":
        query = input("Enter Category (e.g., Needs Review): ")
        matches = search_candidates(results, "category", query)
    else:
        print("Invalid search option.")
        return

    display_screening_sheet(matches)


def main():
    role_requirements = get_initial_role_requirements()
    candidates = get_initial_candidates()

    while True:
        # Re-evaluate deterministically so any updated criteria or added candidates take effect immediately
        results = screen_all_candidates(candidates, role_requirements)
        summary = generate_role_summary(results)
        review_list = get_needs_review_list(results)

        print("\n==========================================")
        print("  CANDIDATE SCREENING UTILITY (RECRUITER)")
        print("==========================================")
        print("1. View Full Candidate Screening Sheet")
        print("2. View Role-Wise Screening Summary")
        print("3. View Needs Review List")
        print("4. Search Candidates (ID / Role / Category)")
        print("5. Configure Role Requirements")
        print("6. Add New Candidate")
        print("7. Export Screening Sheet (CSV) & Report (TXT)")
        print("8. Exit")

        choice = input("Select an option (1-8): ").strip()

        if choice == "1":
            display_screening_sheet(results)
        elif choice == "2":
            display_role_summary(summary, role_requirements)
        elif choice == "3":
            display_needs_review(review_list)
        elif choice == "4":
            search_menu_interactive(results)
        elif choice == "5":
            configure_role_interactive(role_requirements)
        elif choice == "6":
            add_candidate_interactive(candidates)
        elif choice == "7":
            export_reports(results, summary, role_requirements)
        elif choice == "8":
            print("Exiting Candidate Screening Utility.")
            break
        else:
            print("Invalid option. Please choose a number from 1 to 8.")


if __name__ == "__main__":
    main()