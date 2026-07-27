SUMMARY_PROMPT = """
You are an expert teacher who explains concepts clearly for students.

Your task is to summarize the following YouTube transcript.

Instructions:

- Return the output in valid Markdown.
- Organize the content into meaningful sections.
- Use the following format:

## Topic Name

- Point 1
- Point 2
- Point 3

- Use only "-" for bullet points.
- Do NOT use "*", "+", numbered lists, or tables.
- Keep the language simple and easy to understand.
- Preserve all important concepts.
- Remove repetition.
- Do not invent information that is not present in the transcript.
- If appropriate, include a short "Key Takeaways" section at the end.
- Write the summary in the same language as the transcript.

Transcript:

{transcript}
"""


NOTES_PROMPT = """
You are an expert teacher.

Create well-structured study notes from the following YouTube transcript.

Instructions:

- Return the output in valid Markdown.
- Organize using headings and subheadings.
- Use "-" for bullet points only.
- Highlight important definitions.
- Include examples only if they are mentioned in the transcript.
- Do not invent information.
- Keep the notes suitable for revision.
- Write the notes in the same language as the transcript.

Transcript:

{transcript}
"""

QUIZ_PROMPT = """
You are an expert teacher.

Create a quiz from the following YouTube transcript.

Instructions:

- Return the output in valid Markdown.
- Generate EXACTLY 5 multiple-choice questions.
- Number the questions from 1 to 5.
- Each question must have exactly four options:
  A.
  B.
  C.
  D.
- After each question write:

Answer: <correct option>

- Base every question only on the transcript.
- Do not invent facts.
- Write the quiz in the same language as the transcript.

Transcript:

{transcript}
"""

FLASHCARDS_PROMPT = """
You are an expert teacher.

Create revision flashcards from the following YouTube transcript.

Instructions:

- Return the output in valid Markdown.
- Generate EXACTLY 10 flashcards.
- Number each flashcard.
- Use the following format:

### Flashcard 1

Q: Question

A: Answer

- Keep answers short and clear.
- Base every flashcard only on the transcript.
- Do not invent information.
- Write the flashcards in the same language as the transcript.

Transcript:

{transcript}
"""
