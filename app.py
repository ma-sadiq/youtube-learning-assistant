import streamlit as st

from utils.transcript import get_transcript
from utils.llm import (
    generate_summary,
    generate_notes,
    generate_quiz,
    generate_flashcards,
)

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="YouTube Learning Assistant",
    page_icon="🎓",
    layout="wide",
)

# --------------------------------------------------
# Session State
# --------------------------------------------------
if "result" not in st.session_state:
    st.session_state.result = None

if "summary" not in st.session_state:
    st.session_state.summary = None

if "notes" not in st.session_state:
    st.session_state.notes = None

if "quiz" not in st.session_state:
    st.session_state.quiz = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

# --------------------------------------------------
# Sidebar
# --------------------------------------------------
st.sidebar.title("🎓 YouTube Learning Assistant")
st.sidebar.markdown("---")
st.sidebar.info("Paste a YouTube URL to generate study material.\n\nVersion 1.0")

# --------------------------------------------------
# Main Page
# --------------------------------------------------
st.title("🎓 YouTube Learning Assistant")

st.write("""
Transform any YouTube lecture into easy-to-study notes,
summaries, quizzes, and flashcards.
""")

st.markdown("---")

# --------------------------------------------------
# User Input
# --------------------------------------------------
youtube_url = st.text_input("🔗 Enter YouTube Video URL")

analyze = st.button(
    "🚀 Analyze Video",
    use_container_width=True,
)

st.markdown("---")

# --------------------------------------------------
# Fetch Transcript
# --------------------------------------------------
if analyze:

    if youtube_url.strip() == "":
        st.warning("Please enter a YouTube URL.")

    else:

        with st.spinner("Fetching transcript..."):

            try:

                st.session_state.result = get_transcript(youtube_url)

                # Clear previous AI outputs
                st.session_state.summary = None
                st.session_state.notes = None
                st.session_state.quiz = None
                st.session_state.flashcards = None

                st.success("Transcript loaded!")

            except Exception as e:
                st.error(str(e))

# --------------------------------------------------
# Display Transcript
# --------------------------------------------------
if st.session_state.result is not None:

    st.write(f"**Language:** {st.session_state.result['language']}")
    st.write(f"**Translated:** {st.session_state.result['translated']}")

    st.text_area(
        "📄 Transcript",
        st.session_state.result["text"],
        height=400,
    )

    st.divider()

    # --------------------------------------------------
    # AI Tools
    # --------------------------------------------------
    st.subheader("🤖 AI Tools")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("📝 Generate Summary", use_container_width=True):

            with st.spinner("Generating summary..."):

                st.session_state.summary = generate_summary(
                    st.session_state.result["text"]
                )

        if st.button("❓ Generate Quiz", use_container_width=True):

            with st.spinner("Generating quiz..."):

                st.session_state.quiz = generate_quiz(st.session_state.result["text"])

    with col2:

        if st.button("📚 Generate Study Notes", use_container_width=True):

            with st.spinner("Generating study notes..."):

                st.session_state.notes = generate_notes(st.session_state.result["text"])

        if st.button("🧠 Generate Flashcards", use_container_width=True):

            with st.spinner("Generating flashcards..."):

                st.session_state.flashcards = generate_flashcards(
                    st.session_state.result["text"]
                )

    # --------------------------------------------------
    # Summary
    # --------------------------------------------------
    if st.session_state.summary is not None:

        st.divider()

        st.subheader("📝 Summary")

        st.markdown(st.session_state.summary)

        st.download_button(
            label="⬇️ Download Summary (.md)",
            data=st.session_state.summary,
            file_name="summary.md",
            mime="text/markdown",
            use_container_width=True,
        )

    # --------------------------------------------------
    # Study Notes
    # --------------------------------------------------
    if st.session_state.notes is not None:

        st.divider()

        st.subheader("📚 Study Notes")

        st.markdown(st.session_state.notes)

        st.download_button(
            label="⬇️ Download Study Notes (.md)",
            data=st.session_state.notes,
            file_name="study_notes.md",
            mime="text/markdown",
            use_container_width=True,
        )

    # --------------------------------------------------
    # Quiz
    # --------------------------------------------------
    if st.session_state.quiz is not None:

        st.divider()

        st.subheader("❓ Quiz")

        st.markdown(st.session_state.quiz)

        st.download_button(
            label="⬇️ Download Quiz (.md)",
            data=st.session_state.quiz,
            file_name="quiz.md",
            mime="text/markdown",
            use_container_width=True,
        )

    # --------------------------------------------------
    # Flashcards
    # --------------------------------------------------
    if st.session_state.flashcards is not None:

        st.divider()

        st.subheader("🧠 Flashcards")

        st.markdown(st.session_state.flashcards)

        st.download_button(
            label="⬇️ Download Flashcards (.md)",
            data=st.session_state.flashcards,
            file_name="flashcards.md",
            mime="text/markdown",
            use_container_width=True,
        )
