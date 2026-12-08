import random

import streamlit as st

from data.situations import situations
from data.vocabulary import vocabulary

st.set_page_config(page_title="Bloomly", page_icon="🌱", layout="wide")

LANGUAGE_NAMES = {
    "english": "English",
    "portuguese": "Portuguese",
    "french": "French",
    "spanish": "Spanish",
    "mandarin": "Mandarin Chinese",
    "japanese": "Japanese",
    "german": "German",
}
LANGUAGE_VOICES = {
    "english": "en-US", "portuguese": "pt-BR", "french": "fr-FR",
    "spanish": "es-ES", "mandarin": "zh-CN", "japanese": "ja-JP",
    "german": "de-DE",
}
PAGES = ["Home", "Learn", "Practice situations", "My progress"]

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');
.stApp { background: #fff; color: #344438; font-family: 'DM Sans', sans-serif; }
[data-testid="stSidebar"] { background: #f3f7ef; }
h1, h2, h3 { color: #405744; }
.hero { padding: 2.5rem; background: #f3f7ef; border-radius: 20px; text-align:center; }
.hero h1 { font-family:'Playfair Display',serif; font-size: 3rem; }
.eyebrow { color:#789b76; letter-spacing: .16em; font-size:.75rem; font-weight:700; }
.word-card { background:#f3f7ef; border:1px solid #dce6d7; border-radius:18px; padding:2rem; text-align:center; }
</style>
""", unsafe_allow_html=True)

if "completed" not in st.session_state:
    st.session_state.completed = set()
if "language" not in st.session_state:
    st.session_state.language = "english"

st.sidebar.title("Bloomly 🌱")
st.sidebar.caption("Grow your words. Grow yourself.")
page = st.sidebar.radio("Go to", PAGES)


def choose_language():
    keys = list(LANGUAGE_NAMES)
    selected = st.selectbox(
        "What would you like to learn?", keys,
        format_func=lambda key: LANGUAGE_NAMES[key],
        index=keys.index(st.session_state.language), key="language_picker",
    )
    st.session_state.language = selected
    return selected


def heading(title, subtitle):
    st.markdown(f'<div class="hero"><div class="eyebrow">{subtitle}</div><h1>{title}</h1></div>', unsafe_allow_html=True)


def mark_done(label):
    st.session_state.completed.add(label)
    st.success("Nice work! This activity is saved in your progress.")


if page == "Home":
    heading("Grow your words. Grow yourself.", "YOUR LEARNING JOURNEY STARTS HERE")
    st.write("")
    st.write("Discover new words, practice real-life conversations, and build confidence in another language.")
    st.subheader("Learn. Practice. Progress.")
    cols = st.columns(3)
    for col, title, description in zip(cols,
        ["Learn a language", "Real-life situations", "My progress"],
        ["Flashcards, pronunciation, and translation exercises.", "Practice everyday conversations and useful phrases.", "See the activities you have completed."]):
        with col:
            st.markdown(f"### {title}")
            st.write(description)
    choose_language()
    st.info("Choose a section from the sidebar to get started.")

elif page == "Learn":
    language = choose_language()
    language_name = LANGUAGE_NAMES[language]
    words = vocabulary.get(language, [])
    heading(f"Welcome to {language_name}!", "YOUR LEARNING JOURNEY")
    activity = st.tabs(["Vocabulary", "Pronunciation", "Exercises", "Conversation"])

    with activity[0]:
        st.subheader(f"{language_name} vocabulary")
        if not words:
            st.warning("No vocabulary is available for this language yet.")
        else:
            index = st.number_input("Word", min_value=1, max_value=len(words), value=1, step=1, key="vocab_index") - 1
            current = words[index]
            st.markdown('<div class="word-card">', unsafe_allow_html=True)
            st.markdown(f"## {current['word']}")
            if st.button("Reveal translation and example", key="reveal_word"):
                st.session_state.reveal_vocab = True
            if st.session_state.get("reveal_vocab"):
                st.write(f"**Translation:** {current['translation']}")
                st.write(f"**Example:** {current['example']}")
            st.markdown('</div>', unsafe_allow_html=True)

    with activity[1]:
        st.subheader("Practice pronunciation")
        if words:
            index = st.number_input("Choose a word", min_value=1, max_value=len(words), value=1, step=1, key="pron_index") - 1
            current = words[index]
            st.markdown(f"## {current['word']}")
            st.write(f"Translation: {current['translation']} — {index + 1} of {len(words)}")
            import json
            import streamlit.components.v1 as components

            word_json = json.dumps(current["word"])
            voice_json = json.dumps(LANGUAGE_VOICES[language])
            components.html(
                f"<button onclick='const u=new SpeechSynthesisUtterance({word_json});"
                f"u.lang={voice_json};u.rate=0.85;speechSynthesis.cancel();"
                "speechSynthesis.speak(u)'>🔊 Listen</button>",
                height=55,
            )
            st.caption(f"Pronunciation language: {LANGUAGE_VOICES[language]}")

    with activity[2]:
        st.subheader("Vocabulary quiz")
        if words:
            quiz_key = f"quiz_{language}"
            if quiz_key not in st.session_state:
                questions = []
                for item in words:
                    choices = [w["translation"] for w in words if w != item]
                    random.shuffle(choices)
                    choices = [item["translation"], *choices[:3]]
                    random.shuffle(choices)
                    questions.append({"word": item["word"], "answer": item["translation"], "options": choices})
                random.shuffle(questions)
                st.session_state[quiz_key] = {"questions": questions, "index": 0, "score": 0, "answered": False, "done": False}
            quiz = st.session_state[quiz_key]
            if quiz["done"]:
                st.success(f"You got {quiz['score']} out of {len(quiz['questions'])} correct!")
                if st.button("Try again", key="restart_quiz"):
                    del st.session_state[quiz_key]
                    st.rerun()
            else:
                question = quiz["questions"][quiz["index"]]
                st.caption(f"Question {quiz['index'] + 1} of {len(quiz['questions'])}")
                with st.form(f"answer_{language}_{quiz['index']}"):
                    answer = st.radio(f"What does “{question['word']}” mean?", question["options"])
                    submitted = st.form_submit_button("Check answer")
                if submitted:
                    quiz["answered"] = True
                    quiz["correct"] = answer == question["answer"]
                    if quiz["correct"]:
                        quiz["score"] += 1
                if quiz["answered"]:
                    st.success("Correct! Great job.") if quiz["correct"] else st.info(f"The answer is {question['answer']}.")
                    if st.button("Finish quiz" if quiz["index"] == len(quiz["questions"]) - 1 else "Next question", key=f"next_{language}_{quiz['index']}"):
                        quiz["answered"] = False
                        quiz["index"] += 1
                        if quiz["index"] >= len(quiz["questions"]):
                            quiz["done"] = True
                            mark_done(f"{language_name} vocabulary quiz")
                        st.rerun()

    with activity[3]:
        st.subheader(f"Conversation practice in {language_name}")
        topics = {
            "Introductions": "What is your name?",
            "Daily routines": "What time do you usually wake up?",
            "Food and hobbies": "What is your favorite food?",
            "Travel": "Where would you like to travel?",
            "School and friends": "What is your favorite subject at school?",
        }
        topic = st.selectbox("Choose a conversation topic", list(topics))
        st.chat_message("assistant").write(f"Let's talk about {topic.lower()}. {topics[topic]}")
        if "chat" not in st.session_state:
            st.session_state.chat = []
        for speaker, message in st.session_state.chat:
            st.chat_message(speaker).write(message)
        prompt = st.chat_input("Write your response")
        if prompt:
            st.session_state.chat.append(("user", prompt))
            st.session_state.chat.append(("assistant", "That's interesting! Can you tell me a little more?"))
            st.rerun()

elif page == "Practice situations":
    heading("Where would you like to practice?", "LEARN THROUGH EVERYDAY LIFE")
    keys = list(situations)
    selected_key = st.selectbox("Choose a situation", keys, format_func=lambda key: situations[key]["title"])
    selected = situations[selected_key]
    st.subheader(selected["title"])
    st.write(selected["description"])
    vocab_tab, conversation_tab, quiz_tab = st.tabs(["Vocabulary", "Conversation", "Quiz"])
    with vocab_tab:
        word_index = st.number_input("Flashcard", min_value=1, max_value=len(selected["words"]), value=1, step=1, key=f"situation_word_{selected_key}") - 1
        item = selected["words"][word_index]
        st.markdown(f"## {item['word']}")
        if st.toggle("Show meaning", key=f"meaning_{selected_key}_{word_index}"):
            st.write(item["meaning"])
        st.caption(f"Card {word_index + 1} of {len(selected['words'])}")
        done_key = f"{selected['title']} - Vocabulary"
        if st.button("Mark vocabulary completed", key=f"done_{done_key}"):
            mark_done(done_key)
    with conversation_tab:
        for line in selected["conversation"]:
            st.chat_message("user" if line["speaker"] == "You" else "assistant").write(f"**{line['speaker']}:** {line['text']}")
        done_key = f"{selected['title']} - Conversation"
        if st.button("Mark conversation completed", key=f"done_{done_key}"):
            mark_done(done_key)
    with quiz_tab:
        quiz_id = f"situation_quiz_{selected_key}"
        if quiz_id not in st.session_state:
            st.session_state[quiz_id] = {"index": 0, "score": 0, "answered": False, "done": False}
        quiz = st.session_state[quiz_id]
        if quiz["done"]:
            st.success(f"You scored {quiz['score']} out of {len(selected['quiz'])}!")
            if st.button("Restart situation quiz", key=f"restart_{selected_key}"):
                del st.session_state[quiz_id]
                st.rerun()
        else:
            q = selected["quiz"][quiz["index"]]
            st.caption(f"Question {quiz['index'] + 1} of {len(selected['quiz'])}")
            with st.form(f"sit_answer_{selected_key}_{quiz['index']}"):
                answer = st.radio(q["question"], q["options"])
                submitted = st.form_submit_button("Check answer")
            if submitted:
                quiz["answered"] = True
                quiz["correct"] = q["options"].index(answer) == q["answer"]
                quiz["score"] += int(quiz["correct"])
            if quiz["answered"]:
                st.success("Correct!") if quiz["correct"] else st.info(f"The correct answer is {q['options'][q['answer']]}.")
                if st.button("Next question" if quiz["index"] < len(selected["quiz"]) - 1 else "Finish quiz", key=f"sit_next_{selected_key}_{quiz['index']}"):
                    quiz["index"] += 1
                    quiz["answered"] = False
                    if quiz["index"] >= len(selected["quiz"]):
                        quiz["done"] = True
                        mark_done(f"{selected['title']} - Quiz")
                    st.rerun()

else:
    total = len(st.session_state.completed)
    heading("Watch yourself grow 🌱", "YOUR LEARNING GARDEN")
    st.write("Every lesson brings you one step closer to blooming!")
    stage, plant, message = ("🌸", "Blooming Flower", "Amazing! Your learning garden is blooming!") if total >= 18 else (("🌿", "Growing Sprout", "Your plant is growing. Keep going!") if total >= 5 else ("🌱", "Your Seed", "Keep learning! Your journey is just beginning."))
    st.markdown(f"<div class='word-card'><div style='font-size:5rem'>{stage}</div><h2>{plant}</h2><p>{message}</p><h3>{total} activities completed</h3></div>", unsafe_allow_html=True)
    st.progress(min(total / 18, 1.0), text=f"{min(round(total / 18 * 100), 100)}% complete")
    if st.session_state.completed:
        st.subheader("Completed activities")
        for item in sorted(st.session_state.completed):
            st.write(f"✓ {item}")
    else:
        st.caption("Complete a learning activity and it will show up here.")

