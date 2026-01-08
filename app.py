import streamlit as st
import pandas as pd
import PyPDF2
from docx import Document

st.set_page_config(
    page_title="PM Internship Scheme – AI Allocation Engine",
    page_icon="🎓",
    layout="wide"
)
INTERNSHIPS = [
    {
        "id": "INT101",
        "company": "TechCorp",
        "role": "Frontend Developer Intern",
        "skills": ["html", "css", "javascript", "react"],
        "location": "Chennai",
        "sector": "IT",
        "capacity": 2
    },
    {
        "id": "INT102",
        "company": "AI Labs",
        "role": "AI / ML Intern",
        "skills": ["python", "machine learning", "ai", "nlp"],
        "location": "Bangalore",
        "sector": "IT",
        "capacity": 1
    },
    {
        "id": "INT103",
        "company": "FinServe",
        "role": "Finance Intern",
        "skills": ["excel", "finance"],
        "location": "Mumbai",
        "sector": "Finance",
        "capacity": 1
    }
]
class ResumeProcessor:
    def extract_text(self, file):
        if file.name.endswith(".pdf"):
            reader = PyPDF2.PdfReader(file)
            return " ".join(page.extract_text() for page in reader.pages).lower()
        else:
            doc = Document(file)
            return " ".join(p.text for p in doc.paragraphs).lower()

    def extract_skills(self, text):
        SKILLS = [
            "html", "css", "javascript", "react", "angular", "vue",
            "bootstrap", "tailwind",
            "python", "java", "node", "express",
            "machine learning", "ml", "ai", "nlp",
            "tensorflow", "pytorch",
            "chatgpt", "copilot", "github",
            "sql", "excel", "finance"
        ]
        return sorted(set([s for s in SKILLS if s in text]))
st.markdown("""
<style>
/* Header */
.header-box {
    background: linear-gradient(90deg, #667eea, #764ba2);
    padding: 20px;
    border-radius: 14px;
    color: white;
    margin-bottom: 20px;
}

/* Tabs */
.stTabs [data-baseweb="tab"] {
    background-color: #f3f4f8;
    border-radius: 10px;
    padding: 10px 16px;
    font-weight: 600;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(90deg, #667eea, #764ba2);
    color: white;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid #e0e0e0;
}
</style>
""", unsafe_allow_html=True)
def eligibility_card(status, message):
    if status == "Eligible":
        bg = "#e8f5e9"
        border = "#43a047"
        icon = "✅"
        title = "Eligible to Apply"
    else:
        bg = "#fdecea"
        border = "#e53935"
        icon = "❌"
        title = "Not Eligible"

    st.markdown(
        f"""
        <div style="
            background:{bg};
            padding:16px;
            border-left:6px solid {border};
            border-radius:12px;
            margin-bottom:12px;
        ">
            <strong>{icon} {title}</strong><br>
            <span style="color:#444;">{message}</span>
        </div>
        """,
        unsafe_allow_html=True
    )

def allocation_score_card(score):
    if score >= 80:
        color = "#2e7d32"
        label = "Very Good Match"
    elif score >= 60:
        color = "#1565c0"
        label = "Good Match"
    elif score >= 40:
        color = "#ef6c00"
        label = "Average Match"
    else:
        color = "#c62828"
        label = "Low Match"

    st.markdown(
        f"""
        <div style="
            background:#f6f8ff;
            padding:16px;
            border-radius:12px;
            border-left:6px solid {color};
            margin-top:12px;
        ">
            <strong style="color:{color}; font-size:1.05rem;">
                Allocation Score: {score} / 100
            </strong><br>
            <span style="font-size:0.9rem;color:#555;">
                {label}
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )
def allocate_and_suggest(student, internships):
    best_score = 0
    selected = None
    suggestions = []

    for i in internships:
        common_skills = set(student["skills"]) & set(i["skills"])
        skill_match = len(common_skills)

        if skill_match == 0:
            suggestions.append({
                "Suggested Internship": f"{i['role']} - {i['company']}",
                "Matching Skills": 0
            })
            continue

        if i["capacity"] <= 0:
            continue

        score = (
            (skill_match / len(i["skills"])) * 0.6 +
            (0.15 if student["location"] == i["location"] else 0) +
            (0.10 if student["sector"] == i["sector"] else 0) +
            (0.10 if student["category"] in ["SC", "ST", "OBC"] or student["rural"] else 0) +
            (0.05 if not student["past"] else 0)
        )

        if score > best_score:
            best_score = score
            selected = i

    if selected:
        selected["capacity"] -= 1
        return "Eligible", selected, round(best_score * 100, 1), []

    return "Not Eligible", None, 0, suggestions
st.markdown("""
<div class="header-box">
    <h2 style="margin-bottom:4px;">🎓 AI-Based Smart Allocation Engine</h2>
    <p style="margin-top:0; opacity:0.95;">
        PM Internship Scheme – Skill-based & Fair Allocation
    </p>
</div>
""", unsafe_allow_html=True)

tab1, tab2 = st.tabs(["👩‍🎓 Student Check", "🏢 Internship Pool"])

processor = ResumeProcessor()
with tab1:
    col1, col2, col3 = st.columns(3)

    with col1:
        pref_location = st.selectbox(
            "Preferred Location",
            ["Chennai", "Bangalore", "Mumbai", "Coimbatore", "Hyderabad", "Delhi", "Pune", "Kolkata"]
        )
        pref_sector = st.selectbox(
            "Preferred Sector",
            ["IT", "Finance", "Healthcare", "Education", "Manufacturing",
             "Agriculture", "Energy", "Retail", "Transportation"]
        )

    with col2:
        social_category = st.selectbox("Social Category", ["General", "SC", "ST", "OBC"])
        rural = st.checkbox("Rural / Aspirational District")

    with col3:
        past = st.checkbox("Past Internship Participation")

    uploaded = st.file_uploader(
        "Upload Resume (PDF / DOCX)",
        type=["pdf", "docx"]
    )

    if uploaded and st.button("🚀 Check Eligibility"):
        text = processor.extract_text(uploaded)
        skills = processor.extract_skills(text)

        st.markdown("### 🔍 Extracted Skills")
        st.write(skills if skills else "No relevant skills detected")

        student = {
            "skills": skills,
            "location": pref_location,
            "sector": pref_sector,
            "category": social_category,
            "rural": rural,
            "past": past
        }

        status, internship, score, suggestions = allocate_and_suggest(student, INTERNSHIPS)

        st.subheader("📌 Result")

        if status == "Eligible":
            eligibility_card("Eligible", "Congrats! You are eligible for this internship.")

            st.markdown(
                f"""
                <strong>Allocated Internship:</strong><br>
                {internship['role']} – {internship['company']}
                """,
                unsafe_allow_html=True
            )

            allocation_score_card(score)

        else:
            eligibility_card(
                "Not Eligible",
                "Sorry, your resume does not sufficiently match current internship requirements."
            )

            if suggestions:
                st.subheader("🔁 Suggested Internships")
                st.dataframe(pd.DataFrame(suggestions), use_container_width=True)
with tab2:
    st.subheader("Available Internships")
    st.dataframe(pd.DataFrame(INTERNSHIPS), use_container_width=True)
st.markdown("---")
st.markdown(
    """
    <div style="text-align:center; color:#666; font-size:0.8rem;">
        AI-Based Smart Allocation Engine for PM Internship Scheme<br>
        Smart India Hackathon – Prototype Implementation
    </div>
    """,
    unsafe_allow_html=True
)
