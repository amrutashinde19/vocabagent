# app.py

import streamlit as st
import random
from agents.vocab_agent import VocabularyAgent
from agents.quiz_agent import QuizAgent

st.set_page_config(page_title="Personal Vocabulary Agent", layout="centered")

# Initialize agents
vocab_agent = VocabularyAgent()
quiz_agent = QuizAgent()

st.title("📘 Personal Vocabulary Multi-Agent Assistant")

menu = st.sidebar.selectbox(
    "Select Mode",
    ["Learn New Word", "Daily Words", "Quiz", "Revision"]
)

# SESSION STATE 
if 'learned_words' not in st.session_state:
    st.session_state['learned_words'] = []

if 'quiz_answers' not in st.session_state:
    st.session_state['quiz_answers'] = {}

# LEARN NEW WORD 
if menu == "Learn New Word":
    st.header("🔍 Look up a Word")
    word = st.text_input("Enter any English word:", "")

    if st.button("Search"):
        if word.strip() == "":
            st.warning("Please enter a valid word.")
        else:
            result = vocab_agent.get_word_info(word)
            if result:
                st.success(f"Word: {word}")
                st.write("**English Meaning:**", result.get("meaning", "-"))
                st.write("**Marathi Meaning:**", result.get("marathi", "-"))
                st.write("**Example:**", result.get("example", "-"))
                st.write("**Synonyms:**", ", ".join(result.get("synonyms", [])))
                st.write("**Antonyms:**", ", ".join(result.get("antonyms", [])))

                # Save to revision automatically
                st.session_state['learned_words'].append(result)

#DAILY WORDS 
elif menu == "Daily Words":
    st.header("📅 Daily Vocabulary Words")
    count = st.slider("How many words?", 1, 5, 3)

    if st.button("Generate Words"):
        words = vocab_agent.daily_words(count)
        for w in words:
            st.subheader(f"📘 {w.get('meaning','')}")
            st.write("Marathi:", w.get("marathi",""))
            st.write("Example:", w.get("example",""))
            st.write("Synonyms:", ", ".join(w.get("synonyms", [])))
            st.write("Antonyms:", ", ".join(w.get("antonyms", [])))
            st.write("---")
            # Add daily words to revision automatically
            st.session_state['learned_words'].append(w)

# ------------------------------- QUIZ MODE -----------------------------
elif menu == "Quiz":
    st.header("📝 Vocabulary Quiz")
    quiz = quiz_agent.create_quiz(5)

    for q in quiz:
        st.subheader(q.get("question",""))

        # Display options as radio buttons
        answer = st.radio("Choose:", q.get("options", []), key=q.get("id"))

        # Submit button per question
        if st.button(f"Submit Answer {q.get('id')}"):
            st.session_state['quiz_answers'][q.get('id')] = answer

        # Immediate feedback
        if q.get('id') in st.session_state['quiz_answers']:
            selected = st.session_state['quiz_answers'][q.get('id')]
            if selected == q.get("correct"):
                st.success(f"✅ Correct! You chose: {selected}")
            else:
                st.error(f"❌ Wrong! You chose: {selected}. Correct answer: {q.get('correct')}")

# REVISION MODE
elif menu == "Revision":
    st.header("📚 Words You Learned So Far")

    if not st.session_state['learned_words']:
        st.info("You have not learned any words yet.")
    else:
        for item in st.session_state['learned_words']:
            st.subheader(item.get("meaning",""))
            st.write("Marathi:", item.get("marathi",""))
            st.write("Example:", item.get("example",""))
            st.write("Synonyms:", ", ".join(item.get("synonyms", [])))
            st.write("Antonyms:", ", ".join(item.get("antonyms", [])))
            st.write("---")
