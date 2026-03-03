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
        transition: transform 0.2s;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        background-color: #4338CA;
    }
    .stTextArea>div>div>textarea {
        border-radius: 15px;
        background-color: #ffffff;
    }
    .metric-card {
        background-color: #ffffff;
        padding: 25px;
        border-radius: 20px;
        box-shadow: 0 10px 15px -3px rgba(0,0,0,0.1);
        border: 1px solid #E2E8F0;
    }
    h1, h2, h3 {
        color: #1E293B;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    .feedback-card {
        padding: 20px;
        border-radius: 15px;
        margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SESSION STATE ---
if 'role' not in st.session_state:
    st.session_state.role = None
if 'user' not in st.session_state:
    st.session_state.user = None
if 'selected_submission' not in st.session_state:
    st.session_state.selected_submission = None
if 'submissions' not in st.session_state:
    st.session_state.submissions = [
        {"id": 1, "student": "James Peterson", "title": "The Ethical Implications of Genetic Engineering", "date": "Feb 28, 2024", "score": 94, "status": "Graded", "content": "Sample content for genetic engineering essay..."},
        {"id": 2, "student": "Sarah Connor", "title": "Technological Determinism in the 21st Century", "date": "Mar 01, 2024", "score": 88, "status": "Graded", "content": "Sample content for tech determinism essay..."},
    ]

# --- HELPER FUNCTIONS ---
def view_submission_details(sub):
    st.button("← Back to Dashboard", on_click=lambda: st.session_state.update({"selected_submission": None}))
    
    st.title("📄 Evaluation Report")
    st.caption(f"Reference: #AG-77{sub['id']} | Date: {sub['date']}")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(f"""
            <div style="background: white; padding: 40px; border-radius: 30px; border: 2px solid #4F46E5; text-align: center;">
                <h1 style="font-size: 64px; margin: 0; color: #4F46E5;">{sub['score']}</h1>
                <p style="font-weight: bold; color: #64748B; letter-spacing: 2px;">OVERALL GRADE</p>
                <div style="background: #4F46E5; color: white; padding: 8px 16px; border-radius: 12px; display: inline-block; margin-top: 10px; font-weight: bold;">
                    DISTINCTION
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        st.write("---")
        st.write("### AI Analysis")
        st.progress(sub['score']/100, text=f"Grammar: {sub['score']+2}%")
        st.progress((sub['score']-5)/100, text=f"Coherence: {sub['score']-2}%")
        st.progress((sub['score']+4)/100, text=f"Vocabulary: {sub['score']+4}%")
        st.progress((sub['score']-1)/100, text=f"Structure: {sub['score']-1}%")

    with col2:
        st.write(f"### Student: {sub['student']}")
        st.write(f"#### Topic: {sub['title']}")
        with st.expander("View Full Essay Content", expanded=True):
            st.write(sub.get('content', "No content available for this demo submission."))
            
        st.write("---")
        st.write("### Feedback & Suggestions")
        c1, c2 = st.columns(2)
        with c1:
            st.success("#### Strengths")
            st.write("- Clear and concise thesis statement")
            st.write("- Advanced academic vocabulary used correctly")
            st.write("- Strong logical flow in body paragraphs")
        with c2:
            st.warning("#### Areas for Improvement")
            st.write("- Conclusion could be more impactful")
            st.write("- Minor punctuation errors in paragraph 2")
            st.write("- Avoid overused transition words")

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
                    time.sleep(0.01)
                    my_bar.progress(percent_complete + 1, text=progress_text)
                
                new_score = random.randint(75, 98)
                new_sub = {
                    "id": len(st.session_state.submissions) + 1,
                    "student": st.session_state.user,
                    "title": title or "Untitled Work",
                    "date": "Today",
                    "score": new_score,
                    "status": "Graded",
                    "content": content
                }
                st.session_state.submissions.insert(0, new_sub)
                st.session_state.selected_submission = new_sub
                st.rerun()

    with tab2:
        st.subheader("Your Grading Archive")
        for sub in st.session_state.submissions:
            if sub['student'] == st.session_state.user:
                with st.container():
                    c1, c2, c3 = st.columns([3, 1, 1])
                    c1.write(f"**{sub['title']}**\n\n{sub['date']}")
                    c2.write(f"Grade: **{sub['score']}%**")
                    if c3.button("View Report", key=f"std_btn_{sub['id']}"):
                        st.session_state.selected_submission = sub
                        st.rerun()
                    st.write("---")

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
    
    # Custom display for teacher
    for sub in st.session_state.submissions:
        with st.container():
            c1, c2, c3 = st.columns([3, 1, 1])
            with c1:
                st.write(f"**{sub['student']}**")
                st.caption(sub['title'])
            with c2:
                st.write(f"Score: **{sub['score']}%**")
                st.caption(sub['date'])
            with c3:
                if st.button("Review Report", key=f"t_btn_{sub['id']}"):
                    st.session_state.selected_submission = sub
                    st.rerun()
            st.write("---")

# --- MAIN APP LOGIC ---
if st.session_state.role is None:
    login_page()
elif st.session_state.selected_submission is not None:
    # Handle Sidebar even in detail view
    st.sidebar.title("AutoGrade AI")
    st.sidebar.write(f"Logged in as: **{st.session_state.role}**")
    st.sidebar.write("---")
    if st.sidebar.button("Return to Dashboard", key="sidebar_back"):
        st.session_state.selected_submission = None
        st.rerun()
    if st.sidebar.button("Logout"):
        st.session_state.role = None
        st.session_state.selected_submission = None
        st.rerun()
        
    view_submission_details(st.session_state.selected_submission)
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
    st.sidebar.caption("© 2024 AutoGrade AI Academic Suite v2.1")
