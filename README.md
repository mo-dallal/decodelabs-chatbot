# 🤖 DecodeLabs AI Chatbot — Project 1

> Rule-Based AI Chatbot | DecodeLabs Internship — Batch 2026

---

## 📌 Project Overview

A simple **rule-based chatbot** built with pure Python using `if-else` logic and a continuous `while` loop. No machine learning — just clean control flow and decision making.

This is **Project 1** of the DecodeLabs AI Engineering track.

---

## ✨ Features

- 👋 Greets the user in English and Arabic
- 🤔 Answers questions about AI
- 😄 Tells jokes
- ⏰ Shows the current time
- 🆘 Provides a help menu
- 🚪 Handles exit commands gracefully
- 🔄 Runs in a continuous loop until the user exits

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Core programming language |
| `datetime` | Fetching current time |
| Control Flow | if-elif-else decision making |
| While Loop | Keeping the chatbot alive |

---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/decodelabs-chatbot.git
cd decodelabs-chatbot
```

### 2. Run the chatbot
```bash
python decodelabs_chatbot.py
```

> No external libraries needed — runs on standard Python 3!

---

## 💬 Example Conversation

```
==================================================
   DecodeLabs Rule-Based Chatbot — Project 1
==================================================
Type 'bye' or 'exit' to quit.

Bot: Hello! I'm DecodeLabs Bot 🤖 How can I help you?

You: hello
Bot: Hello! Welcome to DecodeLabs Bot 🤖 How can I help you today?

You: what is AI
Bot: Artificial Intelligence (AI) is the simulation of human intelligence in machines.
     I'm a simple example — I use if-else logic to understand and respond to you!

You: joke
Bot: Why do programmers prefer dark mode? Because light attracts bugs! 🐛😄

You: bye
Bot: Goodbye! It was great talking to you. See you! 👋
==================================================
```

---

## 📁 Project Structure

```
decodelabs-chatbot/
│
├── decodelabs_chatbot.py   # Main chatbot script
└── README.md               # Project documentation
```

---

## 🧠 Key Concepts Used

- **Control Flow** — if / elif / else chains
- **Loops** — `while True` for continuous interaction
- **Functions** — `get_response()` and `main()` separated cleanly
- **String Methods** — `.lower()` and `.strip()` for input normalization
- **List Membership** — `any(word in msg for word in [...])` for flexible matching

---

## 👤 Author

**Mostafa Dallal**
DecodeLabs AI Internship — Batch 2026
📧 mostafa.dallal2005@gmail.com

---

## 📄 License

This project is part of the DecodeLabs Industrial Training Program.
© 2026 DecodeLabs | www.decodelabs.tech
