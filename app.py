import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

st.set_page_config(page_title="Interactive Resume - Jitao Zhang", layout="wide")

st.title("Interactive Resume — Jitao Zhang")

st.sidebar.header("Controls")
section = st.sidebar.selectbox("Choose section", ["Summary", "Skills", "Education", "Work History", "Projects"])
highlight = st.sidebar.multiselect("Highlight skills", [], [])
min_prof = st.sidebar.slider("Minimum skill proficiency", 0, 100, 25)
show_timeline = st.sidebar.checkbox("Show experience timeline", True)

# -- Data (extracted from PDF, editable) --
skills = [
    {"skill":"SQL","level":90},
    {"skill":"Python","level":90},
    {"skill":"R","level":80},
    {"skill":"HiveQL","level":75},
    {"skill":"Tableau","level":80},
    {"skill":"Power BI","level":78},
    {"skill":"Git","level":75},
    {"skill":"Machine Learning","level":85},
    {"skill":"Financial Modeling","level":82}
]

education = [
    {"Degree":"Master of Management Analytics (Candidate)","Institution":"Rotman School of Management, University of Toronto","Year":"2026"},
    {"Degree":"Bachelor of Science in Statistics","Institution":"University of British Columbia","Year":"2025"}
]

work = [
    {"Role":"Product Economics Analyst, Research Team","Company":"Payments Canada","Start":"2025-12-01","End":"Present","Summary":"Developed forecasting models for Lynx transaction volumes and values; built Tableau dashboards and centralized master database using SQL and Python."},
    {"Role":"Derivatives Pricing Analyst Intern","Company":"Huatai Securities","Start":"2025-05-01","End":"2025-08-31","Summary":"Conducted P&L attribution and priced structured options using finite difference and Monte Carlo methods."},
    {"Role":"BI Intern, Data Analysis Team","Company":"Yuanshiyun Technology","Start":"2023-06-01","End":"2023-08-31","Summary":"Built dashboards, performed A/B testing, and analyzed user growth across provinces using HiveQL and Excel."}
]

projects = [
    {"Name":"Classifying Fashion with Deep Learning (2025)","Description":"Custom CNN and transfer learning approaches; 93.21% test accuracy on Fashion-MNIST."},
    {"Name":"Predicting Credit Card Payment Defaults (2024)","Description":"Engineered features and tuned classifiers (Logistic Regression, Random Forest, LightGBM); 82.3% test accuracy."}
]

skills_df = pd.DataFrame(skills)
education_df = pd.DataFrame(education)
work_df = pd.DataFrame(work)
projects_df = pd.DataFrame(projects)

if section == "Summary":
    st.header("Professional Summary")
    st.write(
        "Data analyst and Master of Management Analytics candidate with a strong foundation in statistics and hands-on experience in financial modeling, machine learning, and business analytics. Skilled at leveraging data to support strategic decision-making, building and validating decision-making models, and performing Monte Carlo simulations."
    )
    st.subheader("Highlights")
    st.write("- GPA: 4.0/4.0; Entrance Scholarship for Academic Excellence")
    st.write("- Experience building forecasting models, interactive dashboards (Tableau/Power BI), and centralized data pipelines using SQL and Python")
    st.subheader("Quick actions")
    uploaded = st.file_uploader("Upload a PDF resume to replace details (optional)", type=["pdf"])
    if uploaded:
        st.success("Received resume file — you can extend the app to parse it.")

elif section == "Skills":
    st.header("Skills & Proficiency")
    # allow highlighting based on available skills
    available_skills = skills_df["skill"].tolist()
    highlight = st.sidebar.multiselect("Highlight skills", available_skills, default=[]) or []

    filtered = skills_df[skills_df["level"] >= min_prof]
    st.subheader("Skills Table")
    st.table(filtered.rename(columns={"skill":"Skill","level":"Proficiency"}).reset_index(drop=True))

    st.subheader("Proficiency Chart")
    color = ["#636EFA" if s not in highlight else "#EF553B" for s in filtered["skill"]]
    fig = px.bar(filtered, x="skill", y="level", labels={"skill":"Skill","level":"Proficiency (%)"}, color=filtered["skill"], color_discrete_sequence=color)
    fig.update_layout(showlegend=False, yaxis_range=[0,100])
    st.plotly_chart(fig, use_container_width=True)

elif section == "Education":
    st.header("Education")
    st.table(education_df)

elif section == "Work History":
    st.header("Work History")
    st.table(work_df[["Role","Company","Start","End","Summary"]])

    if show_timeline:
        # create timeline chart
        timeline_df = work_df.copy()
        # coerce unparseable strings like 'Present' to NaT, then fill ongoing roles with today
        timeline_df["Start_dt"] = pd.to_datetime(timeline_df["Start"], errors="coerce")
        timeline_df["End_dt"] = pd.to_datetime(timeline_df["End"], errors="coerce")
        timeline_df["End_dt"] = timeline_df["End_dt"].fillna(pd.Timestamp.today())
        timeline_df = timeline_df.sort_values("Start_dt")
        fig2 = px.timeline(timeline_df, x_start="Start_dt", x_end="End_dt", y="Role", color="Company", hover_data=["Summary"])
        fig2.update_yaxes(autorange="reversed")
        st.plotly_chart(fig2, use_container_width=True)

elif section == "Projects":
    st.header("Projects")
    st.table(projects_df)

st.markdown("---")
st.caption("This interactive resume is generated locally. Update the data structures in `app.py` to customize content.")
