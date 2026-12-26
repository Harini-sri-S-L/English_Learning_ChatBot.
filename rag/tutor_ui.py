
import streamlit as st


def display_sources(sources):

    if not sources:
        return

    with st.expander("Retrieved learning sources"):

        for index, source in enumerate(sources, start=1):

            st.write(f"**Source {index}: {source['heading']}**")
            st.caption(f"File: {source['source']}")
            st.caption(
                f"Similarity score: {source['score']:.4f}"
            )

            if index < len(sources):
                st.divider()


def render_ai_tutor():

    st.title("AI English Tutor")

    st.write(
        "Learn English with AI-powered explanations, "
        "grammar corrections and vocabulary assistance."
    )

    st.caption("Powered by Google Gemini and Qdrant Cloud")

    st.caption(
        "Questions are processed by external AI services. "
        "Please avoid sharing personal or sensitive information."
    )

    # Initialize separate tutor chat history
    if "ai_tutor_history" not in st.session_state:

        st.session_state.ai_tutor_history = [
            {
                "role": "assistant",
                "content": (
                    "Hello! I am your AI English Tutor. "
                    "Ask me a question about grammar, "
                    "vocabulary, tenses or English usage!"
                ),
                "sources": []
            }
        ]

    # Clear chat button
    if st.button("Clear AI Tutor Chat", key="clear_ai_tutor"):

        del st.session_state["ai_tutor_history"]

        st.rerun()

    # Display previous messages
    for message in st.session_state.ai_tutor_history:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message["role"] == "assistant":

                display_sources(
                    message.get("sources", [])
                )

    # Accept user question
    question = st.chat_input(
        "Ask your English question...",
        key="ai_tutor_input",
        max_chars=500
    )

    if question and question.strip():

        question = question.strip()

        st.session_state.ai_tutor_history.append({
            "role": "user",
            "content": question,
            "sources": []
        })

        with st.chat_message("user"):

            st.markdown(question)

        with st.chat_message("assistant"):

            try:

                with st.spinner(
                    "Searching learning materials and generating an answer..."
                ):

                    from rag.rag_pipeline import ask_tutor

                    result = ask_tutor(question)

                answer = result["answer"]
                sources = result["sources"]

                st.markdown(answer)

                display_sources(sources)

                st.session_state.ai_tutor_history.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception:

                error_message = (
                    "I could not generate an answer right now. "
                    "Please try again later."
                )

                st.error(error_message)

                st.session_state.ai_tutor_history.append({
                    "role": "assistant",
                    "content": error_message,
                    "sources": []
                })

    st.divider()

    st.caption(
        "AI-generated answers may contain mistakes. "
        "Review the learning sources when needed."
    )
