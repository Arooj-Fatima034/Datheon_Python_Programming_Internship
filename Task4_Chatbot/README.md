# Task 4: Rule-Based Chatbot

This is a rule-based terminal chatbot written in Python. It answers questions about business hours, project submission and certificates by matching keywords in the user's message. The questions and answers are loaded from sample_faq.json.

## Features

- Loads greetings and FAQs from a JSON file
- Cleans the user input (lowercase, removes extra words) using regular expressions
- Understands similar words, for example "timings" is treated as "hours"
- Can answer more than one question in a single message
- Replies to greetings like hello and hi
- Shows a fallback message when it does not understand
- Handles a missing or invalid JSON file by using default data
- Ends the chat with bye, exit or quit

Files used: re and json.

## How to run

1. Keep chatbot.py and sample_faq.json in the same folder.
2. Open a terminal in that folder.
3. Run: python chatbot.py
4. Type your question after "You:". Type bye, exit or quit to stop.

   <img width="1920" height="943" alt="image" src="https://github.com/user-attachments/assets/fc448150-462f-405b-bcf4-b39123071790" />
