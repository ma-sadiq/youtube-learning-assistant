import ollama

from utils.prompts import (
    SUMMARY_PROMPT,
    NOTES_PROMPT,
    QUIZ_PROMPT,
    FLASHCARDS_PROMPT,
)


def generate_summary(transcript):

    prompt = SUMMARY_PROMPT.format(
        transcript=transcript,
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
        transcript=transcript,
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


def generate_quiz(transcript):

    prompt = QUIZ_PROMPT.format(
        transcript=transcript,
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


def generate_flashcards(transcript):

    prompt = FLASHCARDS_PROMPT.format(
        transcript=transcript,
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
