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

Write the summary in:
{output_language}

Transcript:

{transcript}
"""
