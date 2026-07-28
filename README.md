# 🎓 YouTube Learning Assistant

YouTube is a great platform for learning, but revisiting long lectures for revision can be time-consuming.

I built this project to convert educational YouTube videos into concise study material. It extracts the video transcript and uses a local AI model to generate summaries, study notes, quizzes, and flashcards—all from a single YouTube link.

The entire project runs locally using Ollama, so no paid API is required.

---

## Features

- Extract transcripts from YouTube videos
- Generate concise summaries
- Create structured study notes
- Generate multiple-choice quizzes
- Generate revision flashcards
- Download all generated content as Markdown files

---

## Tech Stack

- Python
- Streamlit
- Ollama
- Llama 3.2:1B
- YouTube Transcript API

---

## Screenshots

### Home

![Home](assets/home.png)

### Transcript

![Transcript](assets/transcript.png)

### Summary

![Summary](assets/summary.png)

### Study Notes

![Study Notes](assets/study-notes.png)

### Quiz

![Quiz](assets/quiz.png)

### Flashcards

![Flashcards](assets/flashcards.png)

---

## Running the Project

Clone the repository.

```bash
git clone https://github.com/ma-sadiq/youtube-learning-assistant.git
```

Install the dependencies.

```bash
pip install -r requirements.txt
```

Download the Ollama model.

```bash
ollama pull llama3.2:1b
```

Start the application.

```bash
streamlit run app.py
```

---

## Note

This project uses a local Ollama model, so Ollama must be running before launching the application.

---

## Author

MA Sadiq