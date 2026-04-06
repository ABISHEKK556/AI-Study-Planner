import streamlit as st
import json
import time
from groq import Groq
from planner import generate_plan
from memory import save_plan, load_plan
from reflector import mark_task_completed, reflect_progress
from dotenv import load_dotenv
import os

load_dotenv()


# ---------------- TIMER STATE INIT ----------------

if "timer_running" not in st.session_state:
    st.session_state.timer_running = False

if "start_time" not in st.session_state:
    st.session_state.start_time = None

if "duration" not in st.session_state:
    st.session_state.duration = 0

# ---------------- UI ----------------

st.set_page_config(
    page_title="AI Study Planner",
    page_icon="📚",
    layout="wide"
)

# ---- CSS ----
st.markdown("""
<div style='text-align:center; padding-top:5px;'>

<h1 style="
font-size:72px;
font-weight:900;
margin:0;
line-height:1;
background: linear-gradient(90deg,#00dbde,#0072ff,#7f00ff);
-webkit-background-clip:text;
color:transparent;
letter-spacing:2px;
">

📚 AI Study Planner

</h1>

<h3 style="
font-size:26px;
font-weight:600;
margin:3px 0 6px 0;
color:#dcdcdc;
">

  Your Smart Learning Companion 🚀

</h3>

<p style="
font-size:19px;
color:#bfbfbf;
margin:0;
letter-spacing:0.5px;
">

Plan Smarter • Study Faster • Achieve More

</p>

</div>
""", unsafe_allow_html=True)

st.divider()

st.markdown("""
<style>

.stApp {
background: linear-gradient(135deg,#0f2027,#203a43,#2c5364);
color:white;
}

.sidebar .sidebar-content {
background: #111;
}

h1, h2, h3 {
color: #ffffff;
}

.stButton>button {
background: linear-gradient(90deg,#00c6ff,#0072ff);
border-radius:12px;
color:white;
padding:10px 20px;
font-weight:bold;
border:none;
}

.stTextInput input {
border-radius:10px;
padding:10px;
}

.stTextArea textarea {
border-radius:10px;
}

.css-1d391kg {
background-color:#111;
}

</style>
""", unsafe_allow_html=True)

st.sidebar.image("https://cdn-icons-png.flaticon.com/512/3135/3135755.png", width=80)

st.sidebar.title("AI Study Planner")

st.sidebar.markdown("---")

st.sidebar.markdown("### Action Center")

# ---------------- MENU ----------------

menu = st.sidebar.selectbox(
    "Smart Insights",
    [
        "Study Planner",
        "Progress Dashboard",
        "AI Tutor",
        "Quiz Generator",
        "Flashcard Generator",
        "Smart Schedule",
        "Notes Summarizer",
        "Study Timer",
    ]
)

# ---------------- DASHBOARD ----------------

if menu == "Progress Dashboard":

    st.title("📊 Study Dashboard")

    if "study_plan" not in st.session_state:
        st.warning("Generate a study plan first.")
    else:

        study_plan = st.session_state["study_plan"]

        total_tasks = 0
        completed_tasks = 0

        for day, tasks in study_plan.items():

            for i, task in enumerate(tasks):

                total_tasks += 1

                task_key = f"task_{day}_{i}"

                if task_key in st.session_state and st.session_state[task_key]:
                    completed_tasks += 1

        if total_tasks > 0:
            progress = completed_tasks / total_tasks
        else:
            progress = 0

        st.metric("📚 Total Tasks", total_tasks)
        st.metric("✅ Completed Tasks", completed_tasks)

        st.progress(progress)

        st.success(f"🎯 Progress: {round(progress*100)}% Completed")

# ---------------- STUDY PLANNER ----------------
if menu == "Study Planner":

    st.title("📚 AI Study Planner")

    topic = st.text_input("Enter topic")

    days = st.number_input("Enter number of days", min_value=1, max_value=30)

    # Generate Study Plan
    if st.button("📚 Generate Study Plan"):

        client = Groq(api_key=os.getenv("GROQ_API_KEY"))

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{
                "role": "user",
                "content": f"""
Create a {days}-day study plan for {topic}.

Return ONLY valid JSON in this format:

{{
"Day 1":[{{"task":"task name","status":"pending"}}],
"Day 2":[{{"task":"task name","status":"pending"}}]
}}

Do not include explanation or text.
"""
            }]
        )

        plan_text = response.choices[0].message.content

        import json
        import re

        try:
            # remove markdown formatting if present
            plan_text = plan_text.replace("```json", "").replace("```", "")

            # extract JSON block
            match = re.search(r"\{[\s\S]*\}", plan_text)

            if match:
                json_text = match.group()
                study_plan = json.loads(json_text)

                st.session_state["study_plan"] = study_plan
            else:
                st.error("AI response format error")
                st.write(plan_text)

        except Exception as e:
            st.error("AI response format error")
            st.write(plan_text)

    # Show Study Plan
    if "study_plan" in st.session_state:

        for day, tasks in st.session_state["study_plan"].items():
            st.subheader(f"📅 {day}")
            for i, task in enumerate(tasks):

                task_key = f"task_{day}_{i}"

                if task_key not in st.session_state:
                    st.session_state[task_key] = False

                st.session_state[task_key] = st.checkbox(
                    task["task"],
                    value=st.session_state[task_key],
                    key=f"checkbox_{day}_{i}"
        )
    # Reset Plan
    if st.button("🔄 Reset Study Plan"):

        if "study_plan" in st.session_state:
            del st.session_state["study_plan"]

        st.rerun()

# ---------------- AI TUTOR ----------------

if menu == "AI Tutor":
    st.title("🤖 AI Tutor")
    question = st.text_input("Ask your question")

    if question:

       client = Groq(api_key=os.getenv("GROQ_API_KEY"))
       response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": question}]
        )

       answer = response.choices[0].message.content

       st.write(answer)


# ---------------- QUIZ GENERATOR ----------------

if menu == "Quiz Generator":

    st.title("🧠 Quiz Generator")

    topic = st.text_input("Quiz topic")

    if st.button("Generate Quiz",key="quix_btn"):

        client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": f"Create 5 quiz questions about {topic}"}]
        )

        st.write(response.choices[0].message.content)

        #flash card gen

if menu == "Flashcard Generator":

    st.title("🧠 Flashcard Generator")

    topic = st.text_input("Enter topic")

    if st.button("Generate Flashcards"):

        client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": f"Create 10 flashcards with question and answer about {topic}"}
            ]
        )

        st.write(response.choices[0].message.content)

        #SMART schedule

if menu == "Smart Schedule":

    st.title("📅 Smart Study Schedule")

    topic = st.text_input("Study topic")
    hours = st.number_input("Study hours per day", 1, 12)

    if st.button("Generate Schedule",key="smart_schedule"):

        client = Groq(api_key=os.getenv("GROQ_API_KEY"))

        prompt = f"""
        Create a daily study schedule for learning {topic}
        for {hours} hours with time blocks and breaks.
        """

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )

        st.write(response.choices[0].message.content)


        #NOTEs Summarizer

if menu == "Notes Summarizer":

    st.title("📝 AI Notes Summarizer")

    notes = st.text_area("Paste your notes here")

    if st.button("Summarize Notes",key="summarize_note"):

        client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        prompt = f"Summarize these study notes clearly:\n{notes}"

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )

        st.write(response.choices[0].message.content)

# ---------------- STUDY TIMER ----------------

if menu == "Study Timer":

    st.title("⏱ Pomodoro Timer")

    duration = st.number_input("Enter study time (minutes)", 1, 60, 25)

    # Start Button
    if st.button("Start Study Session"):

        st.session_state.timer_running = True
        st.session_state.start_time = time.time()
        st.session_state.duration = duration * 60

    # Stop Button
    if st.button("Stop Session"):
        st.session_state.timer_running = False

    # Timer Logic
    if st.session_state.timer_running:

        elapsed = int(time.time() - st.session_state.start_time)
        remaining = st.session_state.duration - elapsed

        if remaining > 0:

            mins = remaining // 60
            secs = remaining % 60

            st.info(f"⏳ Time left: {mins}:{secs:02d}")

            progress = elapsed / st.session_state.duration
            st.progress(progress)

            time.sleep(1)
            st.rerun()

        else:
            st.success("✅ Session Completed!")
            st.session_state.timer_running = False


# ---------------- AI STUDY PLAN AGENT ----------------

