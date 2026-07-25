import streamlit as st
from utils.transcript import get_transcript

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="YouTube Learning Assistant",
    page_icon="🎓",
    layout="wide"
)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("🎓 YouTube Learning Assistant")
st.sidebar.markdown("---")
st.sidebar.info(
    "Paste a YouTube URL to generate study material.\n\n"
    "Version 1.0"
)

# -----------------------------
# Main Page
# -----------------------------
st.title("🎓 YouTube Learning Assistant")

st.write(
    """
Transform any YouTube lecture into easy-to-study notes,
summaries, quizzes, and flashcards.
"""
)

st.markdown("---")

youtube_url = st.text_input(
    "🔗 Enter YouTube Video URL"
)

analyze = st.button(
    "🚀 Analyze Video",
    use_container_width=True
)

st.markdown("---")

if analyze:
    if youtube_url.strip() == "":
        st.warning("Please enter a YouTube URL.")
    else:
        st.success("URL received successfully!")

        with st.spinner("Fetching transcript..."):
            try:
                result = get_transcript(youtube_url)

                st.success("Transcript loaded!")

                st.write(f"**Language:** {result['language']}")

                st.write(f"**Translated:** {result['translated']}")

                st.text_area(
                    "Transcript",
                    result["text"],
                    height=400
                )

            except Exception as e:
                st.error(str(e))