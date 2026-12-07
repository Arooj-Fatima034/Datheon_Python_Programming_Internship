import json
import re

STOP_WORDS = {
    "what", "are", "your", "of", "how", "do", "i", "my", "when", "will",
    "the", "is", "can", "to", "a", "you", "me", "we", "and", "please", "tell", "about",
}

SYNONYMS = {
    "timing": "hours", "timings": "hours", "hour": "hours", "time": "hours",
    "open": "hours", "close": "hours", "schedule": "hours",
    "certificates": "certificate", "cert": "certificate",
    "upload": "submit", "send": "submit", "submission": "submit",
    "get": "receive", "projects": "project", "internships": "internship",
}

DEFAULT_DATA = {
    "greetings": ["hello", "hi", "hey", "good morning", "good afternoon"],
    "faqs": [
        {
            "question": "What are your hours of operation?",
            "answer": "We operate Monday through Friday from 9:00 AM to 6:00 PM IST.",
        }
    ],
}


def load_data(filename="sample_faq.json"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("Bot: FAQ file not found, using default data.")
    except json.JSONDecodeError:
        print("Bot: FAQ file is not valid JSON, using default data.")
    return DEFAULT_DATA


def get_words(text):
    words = re.findall(r"[a-z]+", text.lower())
    words = [SYNONYMS.get(word, word) for word in words]
    return {word for word in words if word not in STOP_WORDS}


def is_exit(text):
    return re.search(r"\b(bye|exit|quit)\b", text.lower()) is not None


def is_greeting(text, greetings):
    for greeting in greetings:
        if re.search(r"\b" + re.escape(greeting) + r"\b", text.lower()):
            return True
    return False


def find_answers(text, faqs):
    user_words = get_words(text)
    answers = []
    for faq in faqs:
        question_words = get_words(faq["question"])
        if not question_words:
            continue
        common = user_words & question_words
        score = len(common) / len(question_words)
        if score >= 0.3:
            answers.append(faq["answer"])
    return answers


def main():
    data = load_data()
    greetings = data.get("greetings", [])
    faqs = data.get("faqs", [])

    print("Bot: Hello! Ask me about our hours, project submission or certificates.")
    print("Bot: Type 'bye', 'exit' or 'quit' to end the chat.")

    state = "greeting"

    while state != "exit":
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye!")
            break

        if user_input == "":
            print("Bot: Please type something.")
            continue

        if is_exit(user_input):
            print("Bot: Goodbye! Have a nice day.")
            state = "exit"
            continue

        greeted = is_greeting(user_input, greetings)
        answers = find_answers(user_input, faqs)

        if greeted:
            print("Bot: Hi there! How can I help you?")

        if answers:
            for answer in answers:
                print("Bot:", answer)
            print("Bot: Is there anything else I can help you with?")
            state = "resolved"
        elif not greeted:
            print("Bot: Sorry, I did not understand that. Try asking about hours, project submission or certificates.")
            state = "helping"


main()