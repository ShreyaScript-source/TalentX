
import streamlit as st
import pandas as pd
from pypdf import PdfReader

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="TalentX",
    page_icon="💼",
    layout="wide"
)

# ---------------- SKILL NORMALIZATION ----------------

SKILL_ALIASES = {
    "python programming": "Python",
    "python language": "Python",
    "react.js": "React",
    "reactjs": "React",
    "structured query language": "SQL",
    "machine learning": "Machine Learning",
    "ml": "Machine Learning",
    "hypertext markup language": "HTML",
    "cascading style sheets": "CSS",
    "ms excel": "Excel",
}

def normalize_skill(skill):
    cleaned = str(skill).strip().lower()
    return SKILL_ALIASES.get(cleaned, cleaned.title())

def normalize_skill_list(skills):
    return sorted(set(
        normalize_skill(skill)
        for skill in skills
        if str(skill).strip()
    ))

# ---------------- EMPLOYEE DATABASE ----------------

employee_data = [
    {
        "Name": "Aarav Sharma",
        "Role": "Finance Analyst",
        "Skills": "Python, Excel, Forecasting",
        "Evidence": "Past forecasting project",
        "Availability": "Available"
    },
    {
        "Name": "Priya Verma",
        "Role": "Support Executive",
        "Skills": "HTML, CSS, React",
        "Evidence": "Frontend portfolio",
        "Availability": "Available"
    },
    {
        "Name": "Rahul Singh",
        "Role": "Backend Engineer",
        "Skills": "Python, SQL, Machine Learning",
        "Evidence": "ML project",
        "Availability": "Busy"
    },
    {
        "Name": "Neha Gupta",
        "Role": "Marketing Analyst",
        "Skills": "Retail Analytics, Excel, SQL",
        "Evidence": "Retail analytics project",
        "Availability": "Available"
    },
    {
        "Name": "Kabir Khan",
        "Role": "UI Designer",
        "Skills": "Figma, HTML, CSS",
        "Evidence": "Design portfolio",
        "Availability": "Available"
    }
]

if "employees_data" not in st.session_state:
    st.session_state.employees_data = pd.DataFrame(employee_data)

employees = st.session_state.employees_data

if "approvals" not in st.session_state:
    st.session_state.approvals = {}

if "matching_results" not in st.session_state:
    st.session_state.matching_results = pd.DataFrame()

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #f5f7fb;
}
.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #172554;
}
.subtitle {
    color: #64748b;
    font-size: 16px;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("💼 TalentX")
st.sidebar.caption("AI Talent Intelligence Platform")

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Dashboard",
        "Employees",
        "Project Matching",
        "Skill Gap Analysis",
        "Employee Profiles",
        "Approval Workflow",
        "Resume Analyzer"
    ]
)

st.sidebar.divider()
st.sidebar.success("Demo Mode | Sample Data")

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown(
        '<p class="main-title">Talent Dashboard</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Discover hidden talent within your organization.</p>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Employees", len(employees))

    c2.metric(
        "Available",
        (employees["Availability"] == "Available").sum()
    )

    all_skills = set()

    for skills in employees["Skills"]:
        all_skills.update(
            normalize_skill_list(skills.split(","))
        )

    c3.metric("Unique Skills", len(all_skills))
    c4.metric("Departments", employees["Role"].nunique())

    st.divider()

    st.subheader("📈 TalentX Impact Metrics")

    m1, m2, m3 = st.columns(3)

    m1.metric("Internal Talent Found", "4")
    m2.metric("Hidden Talent Rate", "80%")
    m3.metric("Potential Internal Fill Rate", "75%")

    st.caption(
        "Illustrative metrics based on fictional demo data."
    )

    st.divider()
    st.subheader("Employee Overview")

    st.dataframe(
        employees,
        use_container_width=True,
        hide_index=True
    )

# ---------------- EMPLOYEES ----------------

elif page == "Employees":

    st.title("👥 Employee Directory")

    search = st.text_input(
        "Search employee by name or skill"
    )

    if search:
        filtered = employees[
            employees.astype(str).apply(
                lambda col: col.str.contains(
                    search,
                    case=False,
                    na=False
                )
            ).any(axis=1)
        ]
    else:
        filtered = employees

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.caption(f"{len(filtered)} employee(s) found.")

# ---------------- PROJECT MATCHING ----------------

elif page == "Project Matching":

    st.title("🎯 Smart Project Matching")

    st.write(
        "Describe your project and discover internal talent."
    )

    project = st.text_area(
        "Enter Project Description",
        value=(
            "Nimbus Retail needs a demand forecasting dashboard. "
            "We need a data engineer, time-series forecasting expert, "
            "frontend developer and retail domain knowledge."
        ),
        height=130
    )

    if st.button("🚀 Analyze & Find Talent", type="primary"):

        text = project.lower()
        required_skills = []

        if any(x in text for x in [
            "data engineer",
            "data engineering",
            "etl",
            "data pipeline"
        ]):
            required_skills.extend(["Python", "SQL"])

        if any(x in text for x in [
            "forecast",
            "time-series",
            "time series"
        ]):
            required_skills.append("Forecasting")

        if any(x in text for x in [
            "frontend",
            "front-end",
            "front end"
        ]):
            required_skills.extend(["React", "HTML", "CSS"])

        if any(x in text for x in ["retail", "store"]):
            required_skills.append("Retail Analytics")

        for skill in [
            "Python", "SQL", "React", "HTML",
            "CSS", "Forecasting", "Machine Learning",
            "Excel", "Figma"
        ]:
            if skill.lower() in text:
                required_skills.append(skill)

        required_skills = normalize_skill_list(required_skills)

        if not required_skills:

            st.warning("No required skills identified. Add more project details.")

        else:

            if any(x in text for x in [
                "expert", "advanced", "senior"
            ]):
                level = "Advanced"
            elif any(x in text for x in [
                "beginner", "basic"
            ]):
                level = "Beginner"
            else:
                level = "Intermediate"

            st.success("Project analysis completed!")

            st.subheader("📌 Extracted Requirements")
            st.write("**Required Skills:**", ", ".join(required_skills))
            st.write("**Required Proficiency:**", level)

            results = []

            for _, emp in employees.iterrows():

                employee_skills = normalize_skill_list(
                    emp["Skills"].split(",")
                )

                matched = [
                    skill for skill in required_skills
                    if skill in employee_skills
                ]

                missing = [
                    skill for skill in required_skills
                    if skill not in employee_skills
                ]

                score = round(
                    len(matched) / len(required_skills) * 100
                )

                hidden = any(
                    skill.lower() not in emp["Role"].lower()
                    for skill in matched
                )

                if score >= 75 and emp["Availability"] == "Available":
                    recommendation = "MOVE - PENDING APPROVAL"
                elif score >= 75:
                    recommendation = "HIGH MATCH - CHECK AVAILABILITY"
                elif score >= 40:
                    recommendation = "TRAIN"
                else:
                    recommendation = "HIRE / SEARCH"

                results.append({
                    "Employee": emp["Name"],
                    "Current Role": emp["Role"],
                    "Matched Skills": ", ".join(matched) or "None",
                    "Missing Skills": ", ".join(missing) or "None",
                    "Evidence": emp["Evidence"],
                    "Availability": emp["Availability"],
                    "Match Score": score,
                    "Hidden Talent": "Yes" if hidden else "No",
                    "Recommendation": recommendation
                })

            results.sort(
                key=lambda x: (
                    x["Match Score"],
                    x["Availability"] == "Available"
                ),
                reverse=True
            )

            result_df = pd.DataFrame(results)

            st.session_state.matching_results = result_df

            st.subheader("🏆 Ranked Internal Candidates")

            st.dataframe(
                result_df,
                use_container_width=True,
                hide_index=True
            )

            st.subheader("🔍 Hidden Talent Discovered")

            hidden_people = result_df[
                result_df["Hidden Talent"] == "Yes"
            ]

            if not hidden_people.empty:
                st.dataframe(
                    hidden_people[
                        [
                            "Employee",
                            "Current Role",
                            "Matched Skills",
                            "Evidence",
                            "Recommendation"
                        ]
                    ],
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.info("No hidden talent found for this project.")

            st.subheader("📊 Remaining Skill Gaps")

            covered = set()

            for result in results:
                if result["Match Score"] > 0:
                    covered.update(
                        result["Matched Skills"].split(", ")
                    )

            gaps = [
                skill for skill in required_skills
                if skill not in covered
            ]

            if gaps:
                st.warning(
                    "Skills needing additional attention: "
                    + ", ".join(gaps)
                )
            else:
                st.success("All required skills have internal matches.")

            st.info(
                "Recommendations are suggestions only. "
                "A human manager must approve every assignment."
            )

# ---------------- SKILL GAP ANALYSIS ----------------

elif page == "Skill Gap Analysis":

    st.title("📊 Skill Gap Analysis")

    required = [
        "Python",
        "React",
        "Forecasting",
        "SQL",
        "Machine Learning",
        "Excel",
        "Retail Analytics"
    ]

    for skill in required:

        count = employees["Skills"].apply(
            lambda skills: skill in normalize_skill_list(
                skills.split(",")
            )
        ).sum()

        col1, col2 = st.columns([2, 1])

        col1.write(f"**{skill}**")
        col2.write(f"{count} employee(s) found")

        st.progress(count / len(employees))

    st.divider()

    st.info(
        "This analysis uses fictional sample data."
    )

# ---------------- EMPLOYEE PROFILES ----------------

elif page == "Employee Profiles":

    st.title("👤 Employee Skill Profiles")

    st.write(
        "View and update employee skills, evidence and availability."
    )

    selected_employee = st.selectbox(
        "Select an Employee",
        employees["Name"].tolist()
    )

    emp_index = employees.index[
        employees["Name"] == selected_employee
    ][0]

    emp = employees.loc[emp_index]

    st.subheader(emp["Name"])

    st.write("**Current Role:**", emp["Role"])
    st.write("**Availability:**", emp["Availability"])

    st.subheader("Verified Skills")

    for skill in normalize_skill_list(emp["Skills"].split(",")):
        st.success(skill)

    st.subheader("✏️ Edit Your Skills")

    edited_skills = st.text_input(
        "Enter skills separated by commas",
        value=emp["Skills"],
        key=f"skills_{selected_employee}"
    )

    if st.button("Save Updated Skills"):

        if edited_skills.strip():

            normalized = normalize_skill_list(
                edited_skills.split(",")
            )

            employees.at[emp_index, "Skills"] = ", ".join(normalized)

            st.session_state.employees_data = employees

            st.success("Employee skills updated successfully!")

        else:
            st.warning("Please enter at least one skill.")

    st.subheader("Skill Evidence")
    st.info(emp["Evidence"])

    st.caption(
        "Demo update is stored in the current app session, "
        "not in a permanent database."
    )

# ---------------- APPROVAL WORKFLOW ----------------


elif page == "Approval Workflow":
    st.title("✅ Human Approval Workflow")

    st.write(
        "Managers can review candidate recommendations before assignment."
    )

    results = st.session_state.matching_results

    if results.empty:

        st.warning(
            "First go to Project Matching and analyze a project."
        )

   
    else:
        eligible = results[
            (results["Match Score"] >= 40) &
            (results["Availability"] == "Available")
        ]

        if eligible.empty:
            st.info(
                "No available candidates with a match score of 40% or above."
            )


        else:

            selected_candidate = st.selectbox(
                "Select Candidate for Review",
                eligible["Employee"].tolist()
            )

            candidate = eligible[
                eligible["Employee"] == selected_candidate
            ].iloc[0]

            st.subheader(candidate["Employee"])

            st.write("**Current Role:**", candidate["Current Role"])
            st.write("**Match Score:**", f'{candidate["Match Score"]}%')
            st.write("**Matched Skills:**", candidate["Matched Skills"])
            st.write("**Evidence:**", candidate["Evidence"])
            st.write("**Availability:**", candidate["Availability"])

            current_status = st.session_state.approvals.get(
                selected_candidate,
                "Pending Review"
            )

            st.write("**Approval Status:**", current_status)

            col1, col2 = st.columns(2)

            with col1:
                if st.button("✅ Approve Candidate"):
                    st.session_state.approvals[selected_candidate] = "Approved"
                    st.success("Candidate approved by manager!")
                    st.rerun()

            with col2:
                if st.button("❌ Reject Candidate"):
                    st.session_state.approvals[selected_candidate] = "Rejected"
                    st.warning("Candidate rejected by manager.")
                    st.rerun()

    st.divider()
    st.subheader("Approval Records")

    if st.session_state.approvals:

        approval_df = pd.DataFrame([
            {
                "Employee": name,
                "Status": status
            }
            for name, status in st.session_state.approvals.items()
        ])

        st.dataframe(
            approval_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No approval decisions have been recorded yet.")

    st.caption(
        "This is a demo approval workflow. It does not automatically "
        "change employee assignments."
    )

# ---------------- RESUME ANALYZER ----------------

elif page == "Resume Analyzer":

    st.title("📄 Resume Skill Analyzer")

    st.write(
        "Upload a resume and discover the candidate's skills."
    )

    uploaded_file = st.file_uploader(
        "Upload Resume (PDF or TXT)",
        type=["pdf", "txt"]
    )

    if uploaded_file is not None:

        resume_text = ""

        try:

            if uploaded_file.name.lower().endswith(".txt"):

                resume_text = uploaded_file.read().decode(
                    "utf-8",
                    errors="ignore"
                )

            else:

                pdf_reader = PdfReader(uploaded_file)

                for page in pdf_reader.pages:
                    resume_text += page.extract_text() or ""

                st.success("PDF Resume read successfully!")

            if resume_text.strip():

                skill_list = [
                    "Python", "SQL", "Excel", "React",
                    "HTML", "CSS", "Machine Learning",
                    "Forecasting", "Figma", "Retail Analytics"
                ]

                found_skills = []

                resume_lower = resume_text.lower()

                for skill in skill_list:

                    aliases = [
                        alias for alias, standard in SKILL_ALIASES.items()
                        if standard == skill
                    ]

                    terms = [skill.lower()] + aliases

                    if any(term in resume_lower for term in terms):
                        found_skills.append(skill)

                found_skills = normalize_skill_list(found_skills)

                st.subheader("🔍 Extracted Resume Skills")

                if found_skills:
                    for skill in found_skills:
                        st.success("✅ " + skill)
                else:
                    st.warning("No matching skills found in this resume.")

                st.divider()

                st.subheader("🎯 Skill Matching Analysis")

                required_skills = st.multiselect(
                    "Select Project Required Skills",
                    skill_list,
                    default=[
                        "Python",
                        "SQL",
                        "React",
                        "Forecasting"
                    ]
                )

                matched_skills = [
                    skill for skill in required_skills
                    if skill in found_skills
                ]

                missing_skills = [
                    skill for skill in required_skills
                    if skill not in found_skills
                ]

                if required_skills:

                    score = round(
                        len(matched_skills)
                        / len(required_skills) * 100
                    )

                    st.metric("Candidate Match Score", f"{score}%")

                    st.write(
                        "**Matched Skills:**",
                        ", ".join(matched_skills) or "None"
                    )

                    st.write(
                        "**Missing Skills:**",
                        ", ".join(missing_skills) or "None"
                    )

                    if missing_skills:
                        st.warning(
                            "Training Recommended: "
                            + ", ".join(missing_skills)
                        )
                    else:
                        st.success(
                            "Candidate matches all required skills!"
                        )

                    st.subheader("💡 TalentX Recommendation")

                    if score >= 75:
                        st.success(
                            "MOVE: Candidate can be considered "
                            "for this project, subject to approval."
                        )
                    elif score >= 40:
                        st.info(
                            "TRAIN: Provide training for missing skills: "
                            + ", ".join(missing_skills)
                        )
                    else:
                        st.warning(
                            "HIRE: Consider external hiring "
                            "or searching for another internal candidate."
                        )

                else:
                    st.info("Select at least one required skill.")

            else:
                st.warning(
                    "No readable text found. "
                    "This may be a scanned PDF. OCR is not included."
                )

        except Exception as e:
            st.error(f"Unable to read this resume: {e}")
