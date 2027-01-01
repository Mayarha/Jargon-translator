# Technical Jargon Translator

An interactive Python web application built with **Streamlit** and the **OpenAI Python SDK** (`openai>=1.0.0`) connected to **Groq's** OpenAI-compatible API endpoint. It translates complex technical terms into plain language tailored for different target audiences.

This project demonstrates direct programmatic control over LLM behavior—including custom system prompts, token limits (`max_tokens`), and side-by-side output comparisons across different `temperature` settings.

# Project URL
https://roadmap.sh/projects/openai-api-python

## Features

* **Audience-Targeted System Prompts:** Dynamically adjusts the model's persona (e.g., *Non-Technical Stakeholder*, *10-Year-Old*, *Junior Developer*, *Sci-Fi Fan*).
* **Side-by-Side Temperature Comparison:** Generates responses at both low temperature (`0.1` for literal, deterministic answers) and high temperature (`0.9` for creative, analogy-driven explanations) simultaneously.
* **Token Limit Control:** Interactive slider to adjust `max_tokens` and observe how response length constraints affect output completeness.
* **Modular Architecture:** Separates the API backend logic (`translator.py`) from the Streamlit frontend UI (`app.py`).

## Project Structure

```text
Technical-Jargon-Translator/
├── .env                # Local environment variables (not tracked by Git)
├── .gitignore          # Excludes .env, virtual environments, and cache files
├── README.md           # Project documentation and setup guide
├── Results.JPG         # Screenshot of the running Streamlit interface
├── requirements.txt    # Project dependencies
├── translator.py       # Backend: OpenAI SDK client configured for Groq
└── app.py              # Frontend: Streamlit UI and user controls
```

## Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com
cd YOUR_REPO_NAME
```

### 2. Create and Activate a Virtual Environment
**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Your Groq API Key
1. Create a free account at [Groq Console](https://groq.com) and generate an API key.
2. Create a `.env` file in the root directory of the project and add your key:
```env
GROQ_API_KEY=your_groq_api_key_here
```

## Running the App

Start the Streamlit server from your terminal:
```bash
streamlit run app.py
```

The application will open automatically in your default web browser at `http://localhost:8501`.

## Technologies Used
* **Python 3.10+**
* **OpenAI Python SDK (`openai>=1.0.0`)**
* **Groq API (`openai/gpt-oss-120b`)**
* **Streamlit**
* **python-dotenv**
