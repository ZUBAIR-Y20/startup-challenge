import sqlite3

# Connect to (or create) database
conn = sqlite3.connect("skillmirror.db")
c = conn.cursor()

# Create table if it doesn't exist
c.execute("""
CREATE TABLE IF NOT EXISTS user_responses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    q1 TEXT,
    q2 TEXT,
    q3 TEXT,
    q4 TEXT,
    q5 TEXT,
    gemini_feedback TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")
conn.commit()

import streamlit as st
from google import genai
import os

# --- Set Gemini API key ---
os.environ["GOOGLE_API_KEY"] = "AIzaSyDss27hjusAdW8xYS6jf_O8QBpQD_uQ83c"

# --- Initialize Gemini client ---
gemini_client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

# Function to get AI response
def get_gemini_response(prompt):
    response = gemini_client.models.generate_content(
        model="models/gemini-flash-latest",
        contents=prompt
    )
    return response.text


# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="SkillMirror - AI Career Matcher", page_icon="💎", layout="wide")

# ---------- CUSTOM CSS ----------
st.markdown("""
    <style>
    /* Background gradient */
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #141E30, #243B55);
        color: #F9FAFB;
    }

    /* Remove Streamlit default padding */
    .block-container {
        padding-top: 3rem;
        padding-bottom: 3rem;
    }

    /* Title & Subtitle */
    .title {
        text-align: center;
        font-size: 3rem;
        font-weight: 800;
        color: #ffffff;
        letter-spacing: 1px;
        text-shadow: 0 2px 12px rgba(0,0,0,0.4);
        margin-bottom: 0.5rem;
    }
    .subtitle {
        text-align: center;
        font-size: 1.2rem;
        color: #d1d5db;
        margin-bottom: 3rem;
    }

    /* Glass container */
    .glass-box {
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
        padding: 40px 60px;
        width: 80%;
        max-width: 700px;
        margin: auto;
        color: white;
    }

    /* Make question labels white */
    label, .stTextArea label, .stTextInput label {
        color: #ffffff !important;
        font-weight: 600 !important;
        font-size: 1.05rem !important;
    }

    /* Input field styling */
    input[type="text"], textarea {
        border-radius: 10px !important;
        border: 1px solid #4B5563 !important;
        padding: 10px 15px !important;
        background-color: #F9FAFB !important;
        color: #111827 !important;
        font-size: 16px !important;
    }

    textarea:focus, input[type="text"]:focus {
        border: 2px solid #6366F1 !important;
        box-shadow: 0 0 10px rgba(99,102,241,0.3);
        outline: none !important;
    }

    /* Button */
    div.stButton > button {
        background-color: #ffffff;
        color: #000000 !important;
        border: none;
        padding: 12px 45px;
        border-radius: 10px;
        font-size: 17px;
        font-weight: 600;
        margin-top: 20px;
        transition: all 0.3s ease-in-out;
    }
    div.stButton > button:hover {
        background-color: #4F46E5;
        color: #ffffff !important;
        transform: scale(1.04);
        box-shadow: 0 0 15px rgba(99,102,241,0.5);
    }

    /* Success text */
    .success-msg {
        text-align: center;
        color: #8b9cfb;
        font-size: 1.1rem;
        margin-top: 20px;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)
# ---------- HEADER ----------
st.markdown('<div class="title">💎 SkillMirror</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Discover your true potential through AI-driven personality & career insights</div>', unsafe_allow_html=True)

# 💎 Premium SkillMirror Glass Box (Dark Edition — Polished Spacing)
st.markdown("""
<style>
.glass-box {
    background: linear-gradient(135deg, rgba(20,30,48,0.75), rgba(36,59,85,0.75));
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-radius: 22px;
    border: 1px solid rgba(255, 255, 255, 0.08);
    box-shadow: 0 10px 40px rgba(0,0,0,0.45);
    padding: 50px 60px;
    margin: 60px auto;
    width: 85%;
    max-width: 850px;
    color: #E5E7EB;
    position: relative;
    overflow: hidden;
    transition: all 0.35s ease-in-out;
}

.glass-box::before {
    content: "";
    position: absolute;
    top: -2px; left: -2px; right: -2px; bottom: -2px;
    background: linear-gradient(60deg, #6366F1, #EC4899, #8B5CF6);
    background-size: 400% 400%;
    filter: blur(12px);
    opacity: 0.18;
    z-index: 0;
    animation: glowMove 10s ease infinite;
}

@keyframes glowMove {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.glass-header {
    position: relative;
    z-index: 1;
    text-align: center;
    font-size: 1.8rem;
    font-weight: 700;
    color: #FFFFFF;
    text-shadow: 0 0 14px rgba(99,102,241,0.7);
    letter-spacing: 1.2px;
    margin-bottom: 18px;
    line-height: 1.3;
}

.glass-subtext {
    position: relative;
    z-index: 1;
    text-align: center;
    font-size: 1.05rem;
    color: #A1A1AA;
    font-style: italic;
    margin-bottom: 10px;
    line-height: 1.5;
}
</style>

<div class="glass-box">
    <div class="glass-header">✨ AI Reflection Zone</div>
    <div class="glass-subtext">“Reflect your true potential — every response brings you closer to clarity.”</div>
</div>
""", unsafe_allow_html=True)
st.subheader("🧭 Personality & Career Matcher")
with st.form("skillmirror_form"):
    name = st.text_input("👤 Your Full Name")
    q1 = st.text_area("1️⃣ What kind of activities make you feel most energetic or fulfilled?")
    q2 = st.text_area("2️⃣ Describe a situation where you solved a problem creatively.")
    q3 = st.text_area("3️⃣ Do you prefer working in teams or independently? Why?")
    q4 = st.text_area("4️⃣ What subjects or topics do you enjoy learning about the most?")
    q5 = st.text_area("5️⃣ What type of environment do you feel most productive in (structured, flexible, outdoors, digital, etc.)?")
    submit = st.form_submit_button("✨ Submit & Continue")
if submit:
    if not name.strip():
        st.warning("⚠️ Please enter your name before submitting.")
    else:
        # ---------- Gemini AI Personality & Career Suggestions ----------
        user_data = f"""
Name: {name}
Q1: {q1}
Q2: {q2}
Q3: {q3}
Q4: {q4}
Q5: {q5}
"""

        with st.spinner("🤖 Generating AI personality & career suggestions..."):
            prompt = f"""
You are an expert AI career counselor. Analyze the user's responses and provide:
1. A short personality summary (3-4 sentences)
2. Suggest 2-3 ideal career paths
3. Tone: Encouraging, positive, and professional
User Responses:
{user_data}
"""
            gemini_feedback = get_gemini_response(prompt)

        # ---------- Save to SQLite ----------
        c.execute("""
INSERT INTO user_responses (name, q1, q2, q3, q4, q5, gemini_feedback)
VALUES (?, ?, ?, ?, ?, ?, ?)
""", (name, q1, q2, q3, q4, q5, gemini_feedback))
        conn.commit()

        # ---------- Show Gemini-generated result ----------
        st.subheader("🌟 Your AI Personality & Career Suggestions")
        st.markdown(
            f"<div style='background-color:#ffffff15;padding:20px;border-radius:12px;color:white;font-size:1.05rem;line-height:1.6;'>{gemini_feedback}</div>",
            unsafe_allow_html=True
        )
  # ---------- Skill Fit Visualization (Professional Toggle) ----------
import matplotlib.pyplot as plt
import re

# Combine all responses
all_text = " ".join([q1, q2, q3, q4, q5]).lower()

# Skill categories
skills = ["Creativity", "Teamwork", "Leadership", "Analysis", "Communication", "Problem Solving"]
scores = {skill: 0 for skill in skills}

# Keyword mappings
keywords = {
    "Creativity": ["creative", "design", "idea", "innovative", "art", "create"],
    "Teamwork": ["team", "collaborate", "group", "together", "support"],
    "Leadership": ["lead", "manage", "organize", "guide", "initiative"],
    "Analysis": ["analyze", "research", "data", "logical", "numbers", "ai"],
    "Communication": ["speak", "talk", "communicate", "presentation", "explain"],
    "Problem Solving": ["solve", "fix", "improve", "strategy", "solution"]
}

# Assign simple scores
for skill, words in keywords.items():
    for w in words:
        if re.search(rf"\b{w}\b", all_text):
            scores[skill] += 20  # add 20 per match, cap at 100

skill_names = list(scores.keys())
skill_values = [min(v, 100) for v in scores.values()]

# Toggle for graph visibility
if "show_graph" not in st.session_state:
    st.session_state.show_graph = False

button_label = "📊 View Skill Fit Graph" if not st.session_state.show_graph else "🙈 Hide Skill Fit Graph"

if st.button(button_label, key="graph-btn"):
    st.session_state.show_graph = not st.session_state.show_graph

# Display chart
if st.session_state.show_graph and any(skill_values):
    st.subheader("📈 Your AI-Based Skill Fit Analysis")
    fig, ax = plt.subplots()
    ax.bar(skill_names, skill_values, color="#60a5fa")
    ax.set_title("AI-Based Skill Fit %", fontsize=14, color="white")
    ax.set_ylabel("Score (%)", color="white")
    plt.xticks(rotation=30, color="white")
    plt.yticks(color="white")
    fig.patch.set_facecolor("#141E30")
    st.pyplot(fig)
elif st.session_state.show_graph:
    st.info("⚠️ No skill-related keywords detected. Try describing your experiences in more detail next time!")

st.markdown("""
<style>
.glass-box {
    background: linear-gradient(135deg, rgba(99,102,241,0.15), rgba(236,72,153,0.1));
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border-radius: 20px;
    border: 1px solid rgba(255,255,255,0.15);
    box-shadow: 0 8px 30px rgba(0,0,0,0.3);
    padding: 35px 40px;
    margin: 40px auto;
    width: 85%;
    max-width: 800px;
    color: #f3f4f6;
    transition: all 0.3s ease-in-out;
}
.glass-box:hover {
    transform: scale(1.01);
    box-shadow: 0 8px 45px rgba(99,102,241,0.45);
}

/* Optional header inside box */
.glass-header {
    text-align: center;
    font-size: 1.5rem;
    font-weight: 700;
    color: #ffffff;
    text-shadow: 0 0 10px rgba(236,72,153,0.7);
    margin-bottom: 20px;
    letter-spacing: 1px;
}
</style>

<div class="glass-box">
    <div class="glass-header">📂 View & Export Saved Responses</div>
""", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# --- CSS for button + input styling ---
st.markdown("""
<style>
.view-btn > button {
    background-color: #4F46E5 !important;
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 12px 25px;
    font-size: 16px;
    font-weight: 600;
    transition: all 0.3s ease-in-out;
}
.view-btn > button:hover {
    background-color: #3730A3 !important;
    transform: scale(1.05);
}
.stTextInput>div>div>input {
    border-radius: 10px !important;
    border: 1px solid #4B5563 !important;
    padding: 10px 15px !important;
    background-color: #F9FAFB !important;
    color: #111827 !important;
    font-size: 16px !important;
}
</style>
""", unsafe_allow_html=True)

# --- ensure session state key exists ---
if "show_records" not in st.session_state:
    st.session_state.show_records = False

# --- button label depends on state ---
btn_label = "👁️ View Records" if not st.session_state.show_records else "🙈 Hide Records"

# Use a container so button placement is stable
with st.container():
    if st.button(btn_label, key="toggle-btn", help="Click to view or hide records"):
        st.session_state.show_records = not st.session_state.show_records

# --- show records if toggled on ---
if st.session_state.show_records:
    # Use ASC so newest records appear at the end
    data = c.execute("SELECT * FROM user_responses ORDER BY timestamp ASC").fetchall()

    if data:
        df = pd.DataFrame(data, columns=[
            "ID", "Name", "Q1", "Q2", "Q3", "Q4", "Q5", "Gemini Feedback", "Timestamp"
        ])

        # Search bar for filtering by name or id
        search_term = st.text_input("🔍 Search by Name or ID")
        if search_term.strip():
            df = df[df.apply(lambda row: row.astype(str).str.contains(search_term, case=False).any(), axis=1)]

        # Display DataFrame
        st.dataframe(df, height=350)

        # CSV download button
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="⬇️ Download CSV",
            data=csv,
            file_name="SkillMirror_Records.csv",
            mime="text/csv",
            key="csv-download",
            use_container_width=True
        )

        # Optional: Update / Delete UI (simple)
        st.markdown("### ✏️ Update / 🗑️ Delete a Record")
        selected_ids = df["ID"].tolist()
        selected_id = st.selectbox("Select Record ID to edit/delete", selected_ids)

        # Pre-fill fields from the selected row
        row = df[df["ID"] == selected_id].iloc[0]
        new_name = st.text_input("Name", value=row["Name"])
        new_feedback = st.text_area("Gemini Feedback", value=row["Gemini Feedback"])

        col1, col2 = st.columns(2)
        with col1:
            if st.button("💾 Save Updates"):
                c.execute("""
                    UPDATE user_responses
                    SET name = ?, gemini_feedback = ?
                    WHERE id = ?
                """, (new_name, new_feedback, selected_id))
                conn.commit()
                st.success(f"Record ID {selected_id} updated successfully!")
                st.experimental_rerun()
        with col2:
            if st.button("🗑️ Delete Record"):
                c.execute("DELETE FROM user_responses WHERE id = ?", (selected_id,))
                conn.commit()
                st.success(f"Record ID {selected_id} deleted.")
                st.experimental_rerun()

    else:
        st.info("📭 No records found in the database yet.")
