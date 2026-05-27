import streamlit as st
import pandas as pd
import numpy as np
import time

from sklearn.tree import DecisionTreeClassifier

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Introduction to AI",
    page_icon="🤖",
    layout="wide"
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #0f172a;
    color: white;
}

h1, h2, h3 {
    color: #38bdf8;
}

div.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
    font-size: 16px;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# TITLE
# =====================================================

st.title("🤖 INTRODUCTION TO ARTIFICIAL INTELLIGENCE")

st.write("""
Artificial Intelligence (AI) is the simulation of human intelligence by machines.
""")

# =====================================================
# MACHINE LEARNING MODEL
# =====================================================

X = [
    [90, 85, 40],
    [20, 30, 95],
    [70, 60, 50],
    [95, 90, 30],
    [10, 25, 98],
    [80, 70, 45],
]

y = [
    "AI Engineer",
    "Designer",
    "Data Scientist",
    "AI Engineer",
    "Artist",
    "Data Scientist"
]

model = DecisionTreeClassifier()

model.fit(X, y)

# =====================================================
# SIDEBAR MENU
# =====================================================

menu = st.sidebar.radio(
    "Select Topic",
    [
        "What is AI?",
        "History of AI",
        "AI Applications",
        "AI Quiz",
        "Career Predictor"
    ]
)

# =====================================================
# WHAT IS AI
# =====================================================

if menu == "What is AI?":

    st.header("📘 What is AI?")

    st.write("""
AI can:

✔ Learn from data

✔ Solve problems

✔ Recognize images

✔ Understand speech

✔ Make decisions

### Examples

- ChatGPT
- Self-driving Cars
- Face Recognition
- Smart Assistants
- AI Robots
""")

# =====================================================
# HISTORY
# =====================================================

elif menu == "History of AI":

    st.header("📜 History of AI")

    st.write("""
1950 - Alan Turing introduced AI concepts.

1956 - AI term officially created.

1997 - IBM Deep Blue defeated chess champion.

2011 - Siri virtual assistant launched.

2022 - ChatGPT became popular worldwide.
""")

# =====================================================
# APPLICATIONS
# =====================================================

elif menu == "AI Applications":

    st.header("🚀 AI Applications")

    apps = [
        "🏥 Healthcare",
        "🚗 Self-driving Cars",
        "🎮 Gaming",
        "📚 Education",
        "🏦 Banking",
        "🛒 Shopping Recommendations",
        "🎤 Voice Assistants",
        "📷 Face Recognition",
        "🤖 Robotics"
    ]

    for app in apps:
        st.success(app)

# =====================================================
# QUIZ
# =====================================================

elif menu == "AI Quiz":

    st.header("🧠 AI Quiz")

    questions = [
        {
            "question": "What does AI stand for?",
            "options": [
                "Artificial Intelligence",
                "Automatic Internet",
                "Advanced Input"
            ],
            "answer": "Artificial Intelligence"
        },
        {
            "question": "Which company created ChatGPT?",
            "options": [
                "Google",
                "OpenAI",
                "Microsoft"
            ],
            "answer": "OpenAI"
        },
        {
            "question": "Which field uses AI for disease prediction?",
            "options": [
                "Healthcare",
                "Agriculture",
                "Sports"
            ],
            "answer": "Healthcare"
        }
    ]

    score = 0

    for i, q in enumerate(questions):

        st.subheader(q["question"])

        answer = st.radio(
            "Choose Answer",
            q["options"],
            key=i
        )

        if answer == q["answer"]:
            score += 1

    if st.button("Submit Quiz"):

        st.success(f"Your Score: {score}/{len(questions)}")

# =====================================================
# CAREER PREDICTOR
# =====================================================

elif menu == "Career Predictor":

    st.header("💼 AI Career Predictor")

    math = st.slider("Math Skills", 0, 100, 50)

    logic = st.slider("Logic Skills", 0, 100, 50)

    creativity = st.slider("Creativity", 0, 100, 50)

    if st.button("Predict Career"):

        data = np.array([[math, logic, creativity]])

        prediction = model.predict(data)

        st.success(
            f"Recommended Career: {prediction[0]}"
        )

        st.balloons()

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption("Built with Streamlit + Machine Learning")