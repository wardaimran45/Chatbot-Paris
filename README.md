# 🗼 Parisian Tour Guide Chatbot

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-FF4B4B.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-API-412991.svg)

A full-stack, interactive AI application that serves as a virtual tour guide for Paris. Built with **Python**, **Streamlit**, and the **OpenAI API** (`gpt-4o-mini`), this project demonstrates the integration of Large Language Models (LLMs) into a user-friendly frontend web interface.

---

## ✨ Features

* **💬 Live Conversational AI:** Native chat interface allowing users to ask dynamic, custom questions about Paris.
* **🚗 Route & Distance Calculation:** Pre-configured prompts for quick insights, such as driving distances between major landmarks (e.g., The Louvre to the Eiffel Tower).
* **🏛️ Historical Insights:** Instant location tracking and historical context for monuments like the Arc de Triomphe.
* **🎨 Art & Culture Recommendations:** Curated suggestions for must-see masterpieces at the Louvre.
* **🧠 Contextual Memory:** The chatbot maintains conversation history during the session, allowing for natural, back-and-forth follow-up questions.

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **Backend Logic:** Python
* **AI Engine:** OpenAI API (`gpt-4o-mini` model)
* **Environment Management:** `python-dotenv` for secure secret handling

---

## 🔒 Security First

This project strictly adheres to security best practices. The OpenAI API key is managed via environment variables using a `.env` file, which is deliberately excluded from version control via `.gitignore`. This ensures that sensitive credentials are never leaked into public GitHub histories.

---

## 🚀 Local Setup & Installation

Follow these steps to run the Parisian Chatbot on your local machine.

### 1. Clone the Repository
```bash
git clone [https://github.com/wardaimran45/Chatbot-Paris.git](https://github.com/wardaimran45/Chatbot-Paris.git)
cd Chatbot-Paris