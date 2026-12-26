# AI-Powered Customer Support Voice Services

A simple FAQ voice/text assistant for customer support, built as a learning project.

**Author:** Midhun Chakravarthi R — B.E. Artificial Intelligence & Data Science student (2023–2027), Easa College of Engineering & Technology.
Built with help from Peter (Muse) while learning Python and AI basics. This is a student learning project, not a production system.

## Problem

Customers ask the same questions again and again — opening hours, order tracking, returns, delivery, payment — and wait a long time for support. A simple assistant can answer common questions quickly and reduce repetitive work for the support team.

## What it does

- Answer common customer questions from a FAQ list (`faqs.json`)
- Simple keyword matching to find the best FAQ answer
- Text mode always works — no extra libraries needed
- Optional voice input (microphone) and voice reply, if the optional libraries are installed
- Friendly fallback message when it does not know the answer

## How to run

```bash
python main.py
```

Then type a question, for example:

```
You: What are your opening hours?
Assistant: We are open Monday to Saturday, 9 AM to 6 PM.
```

Type `voice` to speak instead of typing, and `quit` to exit.

### Optional voice mode

```bash
pip install -r requirements.txt
python main.py
```

Voice mode needs a microphone and internet for speech recognition.

## Files

- `main.py` — the assistant (FAQ matching, text input, optional voice)
- `faqs.json` — common questions, keywords, and answers (easy to edit)
- `requirements.txt` — optional voice libraries

## What I learned

- Python basics: functions, JSON files, loops, error handling
- How simple keyword matching can answer FAQs
- How speech recognition and text-to-speech libraries work
- How AI can improve customer experience for repetitive questions

## Future improvements

- Better matching using embeddings / an LLM
- More FAQs and multiple languages
- A simple web or phone interface

## About me

Aspiring software / frontend developer interested in Python, Machine Learning, and Generative AI.
GitHub: https://github.com/midhunvijay202-debug
