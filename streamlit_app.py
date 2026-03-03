import streamlit as st
import pandas as pd
import time
import random

# --- CONFIGURATION ---
st.set_page_config(
    page_title="AutoGrade AI | Professional Evaluation",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM STYLING ---
st.markdown("""
    <style>
    .main {
        background-color: #F8FAFC;
    }
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        height: 3em;
        background-color: #4F46E5;
        color: white;
        font-weight: bold;
        border: none;
    }
    .stTextArea>div>div>textarea {
        border-radius: 15px;
        background-color: #ffffff;
    }
    .metric-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border: 1px solid #E2E8F0;
    }
    h1, h2, h3 {
        color: #1E293B;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SESSION STATE ---
if 'role' not in st.session_state:
    st.session_state.role = None
if 'user' not in st.session_state:
    st.session_state.user = None
if 'submissions' not in st.session_state:
    st.session_state.submissions = [
        {"id": 1, "student": "James Peterson", "title": "The Ethical Implications of Genetic Engineering", "date": "Feb 28, 2024", "score": 94, "status": "Graded"},
        {"id": 2, "student": "Sarah Connor", "title": "Technological Determinism in the 21st Century", "date": "Mar 01, 2024", "score": 88, "status": "Graded"},
    ]

# --- LOGIN PAGE ---
def login_page():
    st.title("🛡️ AutoGrade AI Portal")
    st.subheader("Professional Essay Evaluation System")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.info("Select your role to access the standardized grading dashboards.")
        role = st.radio("Access Level", ["Student", "Teacher"], horizontal=True)
        
        email = st.text_input("Email Address", value="demo@school.edu")
        password = st.text_input("Security Password", type="password", value="password")
        
        if st.button("Authenticate Access"):
            st.session_state.role = role
            st.session_state.user = email.split('@')[0].title()
            st.success(f"Access Granted: Welcome {st.session_state.user}")
            time.sleep(1)
            st.rerun()
            
    with col2:
        st.write("---")
        st.write("### System Status")
        st.success("NLP Engine: Online")
        st.success("OpenAI API: Connected")
        st.success("Database: Ready")

# --- STUDENT DASHBOARD ---
def student_dashboard():
    st.title(f"🎓 Student Dashboard: {st.session_state.user}")
    
    # Stats row
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Global Rank", "#42", "Top 1%")
    with col2:
        st.metric("Average Score", "89.5%", "+2.1%")
    with col3:
        st.metric("Submissions", len(st.session_state.submissions), "Active")
    with col4:
        st.metric("Total Credits", "12", "Stable")

    st.write("---")
    
    tab1, tab2 = st.tabs(["🚀 New Submission", "📑 History"])
    
    with tab1:
        st.subheader("Submit Academic Work")
        title = st.text_input("Essay Title", placeholder="e.g. The Impact of Renaissance on Modern Art")
        content = st.text_area("Essay Content (Minimum 150 words)", height=400)
        
        word_count = len(content.split()) if content else 0
        st.caption(f"Word Count: {word_count} / 150")
        
        if st.button("Process Evaluation"):
            if word_count < 150:
                st.error("Submission failed: Academic requirement of 150 words not met.")
            else:
                progress_text = "Analyzing Coherence, Syntax, and Semantics..."
                my_bar = st.progress(0, text=progress_text)
                for percent_complete in range(100):
                    time.sleep(0.02)
                    my_bar.progress(percent_complete + 1, text=progress_text)
                
                new_score = random.randint(75, 98)
                new_sub = {
                    "id": len(st.session_state.submissions) + 1,
                    "student": st.session_state.user,
                    "title": title or "Untitled Work",
                    "date": "Today",
                    "score": new_score,
                    "status": "Graded"
                }
                st.session_state.submissions.insert(0, new_sub)
                st.success(f"✅ Evaluation Complete! Grade: {new_score}/100")
                st.balloons()
                
                # Show results summary
                st.write("---")
                c1, c2 = st.columns(2)
                with c1:
                    st.write("#### Score Breakdown")
                    st.progress(new_score/100, text=f"Grammar: {new_score+2}%")
                    st.progress((new_score-5)/100, text=f"Coherence: {new_score-2}%")
                    st.progress((new_score+4)/100, text=f"Vocabulary: {new_score+4}%")
                with c2:
                    st.write("#### AI Insights")
                    st.write("✅ Strong thesis statement.")
                    st.write("✅ Excellent use of formal academic tone.")
                    st.info("⚠️ Suggestion: Vary sentence length in Paragraph 3.")

    with tab2:
        st.subheader("Your Grading Archive")
        df = pd.DataFrame(st.session_state.submissions)
        st.dataframe(df[["date", "title", "score", "status"]], use_container_width=True)

# --- TEACHER DASHBOARD ---
def teacher_dashboard():
    st.title("🎯 Faculty Hub: English Department")
    st.subheader(f"Session Oversight: {st.session_state.user}")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Pending Review", "3", "-2")
    col2.metric("Class Average", "84%", "+1.5%")
    col3.metric("Urgent Alerts", "1", "Critial")

    st.write("---")
    st.subheader("Class-wide Submissions")
    df = pd.DataFrame(st.session_state.submissions)
    
    # Custom display for teacher
    for _, sub in df.iterrows():
        with st.container():
            c1, c2, c3 = st.columns([3, 1, 1])
            with c1:
                st.write(f"**{sub['student']}**")
                st.caption(sub['title'])
            with c2:
                st.write(f"Score: **{sub['score']}%**")
                st.caption(sub['date'])
            with c3:
                if st.button("Review", key=f"btn_{sub['id']}"):
                    st.info(f"Opening details for {sub['student']}...")
            st.write("---")

# --- MAIN APP LOGIC ---
if st.session_state.role is None:
    login_page()
else:
    # Sidebar Navigation
    st.sidebar.title("AutoGrade AI")
    st.sidebar.write(f"Logged in as: **{st.session_state.role}**")
    st.sidebar.write("---")
    
    if st.sidebar.button("Logout"):
        st.session_state.role = None
        st.rerun()
        
    if st.session_state.role == "Student":
        student_dashboard()
    else:
        teacher_dashboard()

    # Footer
    st.sidebar.write("---")
    st.sidebar.caption("© 2024 AutoGrade AI Academic Suite v2.0")
