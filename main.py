"""
AI-Powered Customer Support Voice Services
Learning project by Midhun Chakravarthi R, built with help from Peter (Muse).

A simple FAQ assistant for customer support:
- Type a question (always works, no extra libraries needed)
- Or speak, if SpeechRecognition + a microphone are available
- It matches your question to common FAQs and replies in text
  (and speaks the reply if pyttsx3 is installed)

Run:
    python main.py

Optional voice libraries:
    pip install -r requirements.txt
"""

import json
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FAQ_PATH = os.path.join(BASE_DIR, "faqs.json")


def load_faqs():
    with open(FAQ_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def normalize(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def find_best_answer(question, faqs):
    """Simple keyword scoring: count matching words for each FAQ."""
    words = set(normalize(question))
    if not words:
        return None

    best, best_score = None, 0
    for faq in faqs:
        keywords = set()
        for phrase in faq["keywords"]:
            keywords.update(normalize(phrase))
        score = len(words & keywords)
        if score > best_score:
            best, best_score = faq, score

    return best if best_score > 0 else None


def speak(text):
    """Speak aloud if pyttsx3 is installed; otherwise do nothing."""
    try:
        import pyttsx3

        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except Exception:
        pass  # Text reply is enough


def listen():
    """Listen from microphone if possible. Returns None if not available."""
    try:
        import speech_recognition as sr
    except ImportError:
        print("Voice input not installed. Typing instead.")
        print("To enable voice: pip install -r requirements.txt")
        return None

    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening... speak now")
            audio = recognizer.listen(source, timeout=5)
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text
    except Exception as e:
        print(f"Could not hear clearly ({e}). Please type instead.")
        return None


def answer(question, faqs):
    faq = find_best_answer(question, faqs)
    if faq:
        return faq["answer"]
    return (
        "Sorry, I don't have an answer for that yet. "
        "Please contact our support team, or try asking about "
        "orders, delivery, returns, payment, or opening hours."
    )


def main():
    faqs = load_faqs()
    print("=" * 55)
    print("AI Customer Support Assistant")
    print("Type your question, type 'voice' to speak, 'quit' to exit.")
    print("Example: What are your opening hours?")
    print("=" * 55)

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "bye"):
            print("Assistant: Thank you. Goodbye!")
            break
        if user_input.lower() == "voice":
            spoken = listen()
            if not spoken:
                continue
            user_input = spoken

        reply = answer(user_input, faqs)
        print(f"Assistant: {reply}")
        speak(reply)


if __name__ == "__main__":
    main()
