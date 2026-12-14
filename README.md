# 🤖 AI Candidate Screening System

A command-line application that screens job applications using LangGraph, LangChain and Groq.

## ✨ Features

- Identifies the candidate's **experience level**
- Checks the **skill match**
- Gives a **screening decision**

## 🛠️ Tech Stack

- Python 3.10+
- LangGraph
- LangChain (`langchain-groq`)
- Groq (`openai/gpt-oss-120b`)
- python-dotenv

## 📁 Project Structure

```
.
├── graph/
│   ├── state.py             # Workflow state
│   └── workflow.py          # Screening workflow
├── nodes/
│   ├── experience_node.py   # Experience level step
│   ├── skill_node.py        # Skill match step
│   └── decision_nodes.py    # Decision steps
├── config.py                # Model settings
├── llm.py                   # Groq LLM client
├── main.py                  # Entry point
└── requirements.txt         # Dependencies
```

## 🚀 Setup

1. Clone the repository

```bash
git clone https://github.com/sairamadrangi/ai-candidate-screening.git
cd ai-candidate-screening
```

2. Create and activate a virtual environment (Windows)

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install the dependencies

```bash
pip install -r requirements.txt
```

4. Create a `.env` file with your [Groq API key](https://console.groq.com/keys)

```
GROQ_API_KEY=your_groq_api_key_here
```

5. Run the application

```bash
python main.py
```

## 💡 Example

**Input**

```
I have 3 years of experience as a Python developer and have built REST APIs with Django and Flask.
```

**Sample output** (illustrative; actual results may differ)

```
============================================================
SCREENING RESULT
============================================================

Experience Level : Mid-level
Skill Match      : Match

Decision:
Candidate shortlisted for an HR interview.

============================================================
```

## ⚠️ Disclaimer

AI results can be wrong or biased. A person should review them before any hiring decision.

## 👤 Author

[sairamadrangi](https://github.com/sairamadrangi)
