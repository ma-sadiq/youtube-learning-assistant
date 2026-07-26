import ollama

from utils.prompts import SUMMARY_PROMPT
from utils.prompts import NOTES_PROMPT


def generate_summary(transcript):
    """
    Generate a summary using Ollama.
    """

    prompt = SUMMARY_PROMPT.format(
        transcript=transcript, output_language="the original language of the transcript"
    )

    response = ollama.chat(
        model="llama3.2:1b",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return response["message"]["content"]


def generate_notes(transcript):

    prompt = NOTES_PROMPT.format(
        transcript=transcript, output_language="the original language of the transcript"
    )

    response = ollama.chat(
        model="llama3.2:1b", messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]
