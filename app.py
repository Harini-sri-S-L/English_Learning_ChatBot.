import streamlit as st

from rag.tutor_ui import render_ai_tutor

from chatbot.conversation import get_response
from chatbot.daily_sentences import (
    CATEGORIES,
    get_sentences_for_category,
    load_daily_sentences,
)
from chatbot.grammar import correct_sentence
from chatbot.quiz import load_quiz_questions, score_quiz
from chatbot.vocabulary import (
    LEVELS,
    get_practice_options,
    get_words_for_level,
    load_vocabulary,
)
from database.db_manager import (
    get_progress_summary,
    initialize_database,
    record_completed_activity,
    record_quiz_result,
    record_vocabulary_practice,
)


st.set_page_config(
    page_title="English Learning Chatbot",
    page_icon="📘",
    layout="wide",
)

initialize_database()


st.markdown(
    """
    <style>
        :root {
            --plum: #173B65;
            --mauve: #2878D0;
            --peach: #E8F3FF;
            --cream: #F8FBFF;
        }

        .stApp {
            background-color: var(--cream);
            color: var(--plum);
        }

        .stApp h1,
        .stApp h2,
        .stApp h3,
        main label,
        main [role="radiogroup"] label,
        main [data-testid="stMarkdownContainer"],
        main [data-testid="stMarkdownContainer"] p,
        main [data-testid="stMarkdownContainer"] li {
            color: var(--plum) !important;
        }

        [data-testid="stSidebar"] {
            background-color: var(--peach);
            color: var(--plum);
        }

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] [role="radiogroup"] label {
            color: var(--plum) !important;
        }

        [data-testid="stSidebar"] input {
            accent-color: var(--mauve);
        }

        .stButton > button,
        button[data-testid^="stBaseButton-"] {
            background-color: var(--plum) !important;
            border-color: var(--plum) !important;
            color: var(--cream) !important;
        }

        .stButton > button *,
        button[data-testid^="stBaseButton-"] * {
            color: var(--cream) !important;
        }

        .stButton > button:hover,
        button[data-testid^="stBaseButton-"]:hover {
            background-color: var(--mauve) !important;
            border-color: var(--mauve) !important;
            color: var(--cream) !important;
        }

        main [role="radiogroup"] label {
            background-color: var(--plum);
            border-radius: 0.5rem;
            padding: 0.35rem 0.5rem;
        }

        main [role="radiogroup"] label,
        main [role="radiogroup"] label * {
            color: var(--cream) !important;
        }

        input[type="radio"],
        input[type="checkbox"] {
            accent-color: var(--mauve);
            background-color: transparent !important;
        }

        input,
        textarea {
            background-color: var(--plum) !important;
            color: var(--cream) !important;
            border-color: var(--mauve) !important;
            caret-color: var(--cream) !important;
        }

        input::placeholder,
        textarea::placeholder {
            color: var(--peach) !important;
            opacity: 1;
        }

        input:focus,
        textarea:focus {
            outline: 2px solid var(--mauve) !important;
            outline-offset: 1px;
        }

        [data-baseweb="select"] > div,
        [role="listbox"],
        [role="option"] {
            background-color: var(--plum) !important;
            color: var(--cream) !important;
        }

        [data-baseweb="select"] *,
        [role="option"] * {
            color: var(--cream) !important;
        }

        [role="option"]:hover,
        [role="option"][aria-selected="true"] {
            background-color: var(--mauve) !important;
        }

        [data-testid="stChatMessage"] {
            background-color: var(--plum);
            color: var(--cream);
        }

        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p {
            color: var(--cream) !important;
        }

        [data-testid="stVerticalBlockBorderWrapper"],
        [data-testid="stAlert"] {
            background-color: var(--plum) !important;
            border-color: var(--mauve) !important;
            color: var(--cream) !important;
        }

        [data-testid="stVerticalBlockBorderWrapper"] [data-testid="stMarkdownContainer"],
        [data-testid="stVerticalBlockBorderWrapper"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stVerticalBlockBorderWrapper"] h1,
        [data-testid="stVerticalBlockBorderWrapper"] h2,
        [data-testid="stVerticalBlockBorderWrapper"] h3,
        [data-testid="stAlert"] * {
            color: var(--cream) !important;
        }
/* Fix chat message text contrast */

[data-testid="stChatMessage"] {
    background-color: #173B65 !important;
    color: #FFFFFF !important;
    border: 1px solid #2878D0;
    border-radius: 12px;
}

[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] *,
[data-testid="stChatMessage"] [data-testid="stCaptionContainer"],
[data-testid="stChatMessage"] [data-testid="stCaptionContainer"] * {
    color: #FFFFFF !important;
}

/* Fix learning source expander contrast */

[data-testid="stChatMessage"] [data-testid="stExpander"] {
    background-color: #214B78 !important;
    border-radius: 8px;
}

[data-testid="stChatMessage"] [data-testid="stExpander"] * {
    color: #FFFFFF !important;
}

/* Fix chat input contrast */

[data-testid="stChatInput"] textarea {
    background-color: #173B65 !important;
    color: #FFFFFF !important;
    caret-color: #FFFFFF !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #D6E8FF !important;
    opacity: 1 !important;
}


        .welcome-card {
            padding: 2rem;
            border-radius: 16px;
            background: linear-gradient(120deg, var(--plum), var(--mauve));
            color: var(--cream);
            margin-bottom: 1rem;
        }

        .stApp .welcome-card h1,
        .stApp .welcome-card p {
            color: var(--cream) !important;
        }

        .welcome-card h1 {
            margin-bottom: 0.5rem;
        }

        .welcome-card p {
            font-size: 1.1rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


PAGES = {
    "Home": "Welcome to your friendly place to practise English.",
    "English Conversation": "Practise everyday English conversations.",
    "Grammar Correction": "Check a sentence and learn about common grammar mistakes.",
    "Vocabulary Learning": "Explore useful words and practise what you learn.",
    "Grammar Quiz": "Answer grammar questions and check your score.",
    "Daily English Sentences": "Learn useful sentences for everyday situations.",
    "Learning Progress": "Review your learning activities and quiz results.",
    "AI English Tutor": "Learn English with AI-powered answers and learning sources.",
}


st.sidebar.title("English Practice")
st.sidebar.write("Choose what you would like to practise.")
selected_page = st.sidebar.radio(
    "Choose a page",
    options=list(PAGES.keys()),
    label_visibility="collapsed",
)


if selected_page == "Home":
    st.markdown(
        """
        <div class="welcome-card">
            <h1>Learn English, one small step at a time</h1>
            <p>Practise a little every day. You can do it!</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write(
        "Choose a learning section from the menu on the left. "
        "Your completed practice is saved on this computer."
    )

    progress = get_progress_summary()
    st.subheader("Your progress at a glance")
    progress_columns = st.columns(4)
    progress_columns[0].metric(
        "Activities completed", progress["total_activities"]
    )
    progress_columns[1].metric(
        "Quizzes completed", progress["quizzes_completed"])
    progress_columns[2].metric(
        "Vocabulary practices", progress["vocabulary_practices"]
    )
    average_score = progress["average_quiz_score"]
    progress_columns[3].metric(
        "Average quiz score",
        f"{average_score:.1f}%" if average_score is not None else "No quizzes",
        help="Take a quiz to see your average score.",
    )

    st.subheader("Your learning sections")
    module_names = list(PAGES.keys())[1:]
    for start in range(0, len(module_names), 3):
        columns = st.columns(3)
        for column, module_name in zip(columns, module_names[start: start + 3]):
            with column:
                with st.container(border=True):
                    st.markdown(f"### {module_name}")
                    st.write(PAGES[module_name])
elif selected_page == "AI English Tutor":
    render_ai_tutor()

elif selected_page == "English Conversation":
    st.title(selected_page)
    st.write(
        "Write in English. I use simple rules to reply, so I may not understand every sentence."
    )

    if "conversation_history" not in st.session_state:
        st.session_state.conversation_history = [
            {
                "role": "assistant",
                "content": "Hello! Let's practise English together. How are you today?",
            }
        ]

    if st.button("Clear conversation"):
        st.session_state.conversation_history = [
            {
                "role": "assistant",
                "content": "Hello! Let's practise English together. How are you today?",
            }
        ]
        st.rerun()

    for message in st.session_state.conversation_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    user_message = st.chat_input("Type a message in English")
    if user_message and user_message.strip():
        assistant_reply = get_response(user_message)
        record_completed_activity("conversation", "English Conversation")
        st.session_state.conversation_history.append(
            {"role": "user", "content": user_message.strip()}
        )
        st.session_state.conversation_history.append(
            {"role": "assistant", "content": assistant_reply}
        )
        st.rerun()
elif selected_page == "Vocabulary Learning":
    st.title(selected_page)
    st.write("Choose a difficulty, learn a word, then practise its meaning.")

    vocabulary = load_vocabulary()
    level = st.selectbox("Choose your level", LEVELS)
    words_for_level = get_words_for_level(vocabulary, level)
    word_names = [word["word"] for word in words_for_level]
    selected_word_name = st.selectbox("Choose a word", word_names)
    selected_word = next(
        word for word in words_for_level if word["word"] == selected_word_name
    )

    st.subheader(selected_word["word"].capitalize())
    st.write(f"**Meaning:** {selected_word['meaning']}")
    st.write(f"**Example:** {selected_word['example']}")
    if selected_word["synonyms"]:
        st.write(f"**Synonyms:** {', '.join(selected_word['synonyms'])}")
    if selected_word["antonyms"]:
        st.write(f"**Antonyms:** {', '.join(selected_word['antonyms'])}")

    st.subheader("Practise this word")
    practice_options = get_practice_options(vocabulary, selected_word)
    answer = st.radio(
        f"What does “{selected_word['word']}” mean?",
        practice_options,
        key=f"vocabulary_answer_{selected_word['word']}",
    )
    if st.button("Check my answer"):
        is_correct = answer == selected_word["meaning"]
        record_vocabulary_practice(selected_word["word"], is_correct)
        st.session_state.vocabulary_practice_count = (
            st.session_state.get("vocabulary_practice_count", 0) + 1
        )
        st.session_state.vocabulary_last_result = (
            selected_word["word"],
            is_correct,
        )

    last_result = st.session_state.get("vocabulary_last_result")
    if last_result and last_result[0] == selected_word["word"]:
        if last_result[1]:
            st.success("Correct! You matched the word to its meaning.")
        else:
            st.info(f"Good try! The meaning is: {selected_word['meaning']}")
elif selected_page == "Grammar Quiz":
    st.title(selected_page)
    st.write("Choose the best answer for each question, then check your results.")

    quiz_size = st.selectbox(
        "How many questions would you like?", (10, 25, 50))
    questions = load_quiz_questions()[:quiz_size]

    with st.form("grammar_quiz_form"):
        selected_answers = {}
        for number, question in enumerate(questions, start=1):
            st.markdown(f"**{number}. {question['question']}**")
            selected_answers[question["id"]] = st.radio(
                f"Answer for question {number}",
                question["options"],
                index=None,
                key=f"grammar_quiz_{question['id']}",
                label_visibility="collapsed",
            )
        submitted = st.form_submit_button("Submit quiz")

    if submitted:
        answers = {
            question["id"]: (
                selected_answers[question["id"]]
                if selected_answers[question["id"]] in question["options"]
                else None
            )
            for question in questions
        }
        quiz_result = score_quiz(questions, answers)
        record_quiz_result(
            "Grammar Quiz",
            quiz_result["score"],
            quiz_result["total"],
        )
        st.session_state.grammar_quiz_result = quiz_result

    result = st.session_state.get("grammar_quiz_result")
    if result and result["total"] == quiz_size:
        st.subheader(f"Your score: {result['score']} out of {result['total']}")
        st.progress(result["score"] / result["total"])

        for number, answer_result in enumerate(result["results"], start=1):
            with st.container(border=True):
                st.markdown(f"**{number}. {answer_result['question']}**")
                if answer_result["is_correct"]:
                    st.success("Correct!")
                else:
                    if answer_result["selected_answer"] is None:
                        st.warning("You did not choose an answer.")
                    else:
                        st.error(
                            f"Your answer: {answer_result['selected_answer']}"
                        )
                    st.write(
                        f"**Correct answer:** {answer_result['correct_answer']}"
                    )
                st.write(f"**Why:** {answer_result['explanation']}")
elif selected_page == "Grammar Correction":
    st.title(selected_page)
    st.write(
        "Write a sentence and I will check for a few common grammar mistakes. "
        "This simple tool cannot find every mistake."
    )

    sentence = st.text_area("Write your sentence in English")
    if st.button("Check my sentence"):
        if not sentence.strip():
            st.warning("Please write a sentence first.")
        else:
            grammar_result = correct_sentence(sentence)
            record_completed_activity(
                "grammar_correction", "Grammar correction")
            st.session_state.grammar_result = grammar_result

    result = st.session_state.get("grammar_result")
    if result and result["original"] == sentence.strip():
        st.subheader("Suggested sentence")
        st.write(result["corrected"])
        if result["was_corrected"]:
            st.subheader("What changed?")
            for explanation, example in zip(
                result["explanations"], result["examples"]
            ):
                st.write(f"- {explanation}")
                st.caption(f"Example: {example}")
        else:
            st.info(result["explanations"][0])
        st.caption(
            "This checker uses a small set of rules, so it may miss other mistakes."
        )
elif selected_page == "Daily English Sentences":
    st.title(selected_page)
    st.write("Choose a situation and explore useful English sentences.")

    daily_sentences = load_daily_sentences()
    category = st.selectbox("Choose a situation", CATEGORIES)
    sentences_for_category = get_sentences_for_category(
        daily_sentences, category)
    sentence_text = st.selectbox(
        "Choose a sentence",
        [sentence["sentence"] for sentence in sentences_for_category],
    )
    selected_sentence = next(
        sentence
        for sentence in sentences_for_category
        if sentence["sentence"] == sentence_text
    )

    st.subheader(selected_sentence["sentence"])
    st.write(f"**Meaning:** {selected_sentence['meaning']}")
    st.write(f"**When to use it:** {selected_sentence['situation']}")
    if st.button("Mark sentence as practised"):
        record_completed_activity("daily_sentence", "Daily English sentence")
        st.success("Sentence practice saved!")
elif selected_page == "Learning Progress":
    st.title(selected_page)
    st.write("Here is a summary of the learning activities saved on this computer.")

    progress = get_progress_summary()
    columns = st.columns(4)
    columns[0].metric("Activities completed", progress["total_activities"])
    columns[1].metric("Quizzes completed", progress["quizzes_completed"])
    columns[2].metric("Vocabulary practices", progress["vocabulary_practices"])
    average_score = progress["average_quiz_score"]
    columns[3].metric(
        "Average quiz score",
        f"{average_score:.1f}%" if average_score is not None else "No quizzes",
        help="Take a quiz to see your average score.",
    )

    if not progress["activity_counts"]:
        st.info("Complete a quiz or practise a learning activity to see your progress.")
    else:
        activity_labels = {
            "conversation": "Conversation",
            "daily_sentence": "Daily sentences",
            "grammar_correction": "Grammar checks",
            "quiz": "Quizzes",
            "vocabulary_practice": "Vocabulary practice",
        }
        chart_data = {
            "Activity": [
                activity_labels.get(
                    activity["activity_type"],
                    activity["activity_type"].replace("_", " ").title(),
                )
                for activity in progress["activity_counts"]
            ],
            "Completed": [
                activity["completed_count"]
                for activity in progress["activity_counts"]
            ],
        }
        st.subheader("Activities by type")
        st.bar_chart(chart_data, x="Activity", y="Completed")
        st.table(
            [
                {
                    "Activity": activity_labels.get(
                        activity["activity_type"],
                        activity["activity_type"].replace("_", " ").title(),
                    ),
                    "Completed": activity["completed_count"],
                    "Last completed": activity["last_completed_at"],
                }
                for activity in progress["activity_counts"]
            ]
        )

    if progress["quiz_attempts"]:
        st.subheader("Quiz scores over time")
        st.line_chart(
            {
                "Score (%)": [
                    attempt["score_percentage"]
                    for attempt in progress["quiz_attempts"]
                ]
            }
        )
else:
    st.title(selected_page)
    st.info(
        f"{PAGES[selected_page]} This section will be added in a later stage.")
