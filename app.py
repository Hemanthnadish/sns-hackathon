import streamlit as st
import pandas as pd
import PyPDF2
from docx import Document

# ---------------- PAGE CONFIG ----------------
st.set_page_config("PM Internship Scheme – AI Allocation Engine", "🎓", layout="wide")

# ---------------- SESSION STATE ----------------
if "page" not in st.session_state:
    st.session_state.page = "home"

if "users" not in st.session_state:
    st.session_state.users = {}

# ---------------- INTERNSHIP DATA ----------------
if "internships" not in st.session_state:
    st.session_state.internships = [
        {"id":"INT101","company":"TechCorp","role":"Frontend Intern","skills":"html css javascript react","location":"Chennai","sector":"IT","capacity":3},
        {"id":"INT102","company":"CloudNova","role":"Backend Intern","skills":"python node express mongodb","location":"Chennai","sector":"IT","capacity":2},
        {"id":"INT201","company":"WebWorks","role":"Frontend Intern","skills":"html css javascript ui","location":"Coimbatore","sector":"IT","capacity":2},
        {"id":"INT301","company":"AI Labs","role":"AI Intern","skills":"python machine learning ai nlp","location":"Bangalore","sector":"IT","capacity":2},
        {"id":"INT401","company":"EduSpark","role":"EdTech Intern","skills":"content teaching communication","location":"Madurai","sector":"Education","capacity":2},
    ]

# ---------------- RESUME PROCESSOR ----------------
class ResumeProcessor:
    def extract_text(self, file):
        if file.name.endswith(".pdf"):
            reader = PyPDF2.PdfReader(file)
            return " ".join(p.extract_text() for p in reader.pages if p.extract_text()).lower()
        else:
            doc = Document(file)
            return " ".join(p.text for p in doc.paragraphs).lower()

    def extract_skills(self, text):
        SKILLS = ["html","css","javascript","react","python","node","express","mongodb",
                  "machine learning","ai","nlp","pandas","sql","excel","java","flutter",
                  "docker","aws","linux"]
        return sorted(set([s for s in SKILLS if s in text]))

processor = ResumeProcessor()

# ---------------- UI CSS ----------------
st.markdown("""
<style>
.banner{background-image:url("https://images.unsplash.com/photo-1522071820081-009f0129c71c");
background-size:cover;padding:90px;border-radius:20px;color:white;text-align:center;}
.glass{background:rgba(255,255,255,0.95);padding:25px;border-radius:18px;
box-shadow:0 10px 30px rgba(0,0,0,0.25);}
.big-btn button{height:65px;font-size:20px;font-weight:700;border-radius:14px;}
.result-card{background:linear-gradient(135deg,#43cea2,#185a9d);
padding:25px;border-radius:18px;color:white;}
</style>
""", unsafe_allow_html=True)

# ==================================================
# 🏠 HOME
# ==================================================
if st.session_state.page == "home":

    st.markdown("""
    <div class="banner">
        <h1>🎓 PM Internship Scheme</h1>
        <h3>AI Based Smart Allocation Portal</h3>
        <p>Login to Continue</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="big-btn">', unsafe_allow_html=True)
        if st.button("👩‍🎓 Student Portal", use_container_width=True):
            st.session_state.page = "choose_student"; st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="big-btn">', unsafe_allow_html=True)
        if st.button("🏢 Admin Portal", use_container_width=True):
            st.session_state.page = "choose_admin"; st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    st.stop()

# ==================================================
# CHOOSE PAGES
# ==================================================
def choose_page(role):
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.title("Create Account or Login")
    if st.button("🆕 Create Account", use_container_width=True):
        st.session_state.page = f"{role}_signup"; st.rerun()
    if st.button("🔐 Login", use_container_width=True):
        st.session_state.page = f"{role}_login"; st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("⬅ Back"):
        st.session_state.page="home"; st.rerun()
    st.stop()

if st.session_state.page=="choose_student": choose_page("student")
if st.session_state.page=="choose_admin": choose_page("admin")

# ==================================================
# SIGNUP
# ==================================================
def signup_page(role):
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.title("Create Account")
    name = st.text_input("Full Name")
    email = st.text_input("Email ID")
    password = st.text_input("Password", type="password")

    if st.button("Create Account"):
        if not name or not email or not password:
            st.warning("Fill all details")
        elif email in st.session_state.users:
            st.error("Account already exists. Please login.")
        else:
            st.session_state.users[email] = {"password": password, "role": role}
            st.success("Account created successfully. Please login.")
            st.session_state.page = f"{role}_login"; st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)
    if st.button("⬅ Back"):
        st.session_state.page=f"choose_{role}"; st.rerun()
    st.stop()

# ==================================================
# LOGIN
# ==================================================
def login_page(role):
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.title("Login")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = st.session_state.users.get(email)
        if user and user["password"] == password and user["role"] == role:
            st.session_state.page = role; st.rerun()
        else:
            st.error("Invalid login or wrong portal selected")

    st.markdown('</div>', unsafe_allow_html=True)
    if st.button("⬅ Back"):
        st.session_state.page=f"choose_{role}"; st.rerun()
    st.stop()

if st.session_state.page=="student_signup": signup_page("student")
if st.session_state.page=="student_login": login_page("student")
if st.session_state.page=="admin_signup": signup_page("admin")
if st.session_state.page=="admin_login": login_page("admin")

# ==================================================
# 🏢 ADMIN PAGE
# ==================================================
if st.session_state.page=="admin":
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.title("🏢 Admin – Add Internship")

    with st.form("add"):
        id=st.text_input("ID")
        company=st.text_input("Company")
        role=st.text_input("Role")
        skills=st.text_input("Skills")
        location=st.selectbox("Location",["Chennai","Coimbatore","Bangalore","Madurai","Salem","Trichy"])
        sector=st.selectbox("Sector",["IT","Finance","Healthcare","Education","Manufacturing"])
        cap=st.number_input("Capacity",1,20,1)
        if st.form_submit_button("Add Internship"):
            st.session_state.internships.append({
                "id":id,"company":company,"role":role,"skills":skills.lower(),
                "location":location,"sector":sector,"capacity":cap
            })
            st.success("Internship Added")

    st.dataframe(pd.DataFrame(st.session_state.internships))
    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("🚪 Logout"):
        st.session_state.page="home"; st.rerun()
    st.stop()

# ==================================================
# 👩‍🎓 STUDENT PAGE
# ==================================================
st.markdown('<div class="glass">', unsafe_allow_html=True)
st.title("👩‍🎓 Internship Eligibility Check")

c1,c2,c3=st.columns(3)
with c1:
    pref_location=st.selectbox("Preferred Location",["Chennai","Coimbatore","Bangalore","Madurai","Salem","Trichy"])
    pref_sector=st.selectbox("Preferred Sector",["IT","Finance","Healthcare","Education","Manufacturing"])
with c2:
    category=st.selectbox("Category",["General","SC","ST","OBC"])
    rural=st.checkbox("Rural Area")
with c3:
    past=st.checkbox("Past Internship")

uploaded=st.file_uploader("Upload Resume",["pdf","docx"])

def allocate(student, internships):
    best=None; best_score=0; reasons=[]
    for i in internships:
        skills=i["skills"].split()
        common=set(student["skills"]) & set(skills)
        if not common or student["location"]!=i["location"] or i["capacity"]<=0:
            continue
        score=(len(common)/len(skills))*70
        if student["sector"]==i["sector"]: score+=10
        if student["category"] in ["SC","ST","OBC"] or student["rural"]: score+=15
        if not student["past"]: score+=5
        if score>best_score:
            best_score=score; best=i; reasons=list(common)
    if best:
        best["capacity"]-=1
        return best, round(best_score,1), reasons
    return None,0,[]

if uploaded and st.button("🚀 Check Eligibility"):
    text=processor.extract_text(uploaded)
    skills=processor.extract_skills(text)
    st.write("### 🔍 Skills Found:", skills)

    student={"skills":skills,"location":pref_location,"sector":pref_sector,
             "category":category,"rural":rural,"past":past}

    internship,score,reasons=allocate(student, st.session_state.internships)

    if internship:
        st.markdown(f"""
        <div class="result-card">
            <h3>✅ Internship Allocated</h3>
            <b>{internship['role']}</b> – {internship['company']} ({internship['location']})<br><br>
            <b>Match Percentage:</b> {score}%
        </div>
        """, unsafe_allow_html=True)
        st.progress(int(score))
        st.info("Matched Skills: " + ", ".join(reasons))
    else:
        st.error("❌ No matching internship found")

st.markdown('</div>', unsafe_allow_html=True)

if st.button("🚪 Logout"):
    st.session_state.page="home"; st.rerun()
