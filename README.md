# Cold Email Generator

> Paste a job posting URL — get a tailored cold email in seconds. Scrapes the job description, matches it against a portfolio vector store, and uses an LLM to write a personalized outreach email.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-0.x-1C3C3C?logo=langchain&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Store-6B48FF)
![Groq](https://img.shields.io/badge/Groq-Llama_3.1_70B-F55036)

---

## How it works

```
Job Posting URL
      │
      ▼
WebBaseLoader ──► scrape raw page text
      │
      ▼
clean_text() ──► strip HTML, boilerplate, noise
      │
      ▼
LLM (Llama 3.1 70B via Groq)
      │  extract: role, experience, required skills
      ▼
JSON job object
      │
      ├──► skills list
      │         │
      │         ▼
      │   ChromaDB vector store
      │   query_links(skills) ──► relevant portfolio URLs
      │
      ▼
LLM prompt: job + portfolio links
      │
      ▼
Cold email output ──► displayed in Streamlit
```

The portfolio is stored as embeddings in ChromaDB (`vector_store/`). When the LLM extracts required skills from the job posting, the vector store returns the most semantically relevant portfolio projects — so the email references work that actually matches what the employer needs.

---

## Features

- **One-click scraping** — paste any careers page URL, the app handles the rest
- **Vector-powered portfolio matching** — ChromaDB semantic search picks the most relevant portfolio links for each job
- **Structured extraction** — LLM returns clean JSON (role, experience, skills, description) before writing the email
- **Fast inference** — runs on Llama 3.1 70B via Groq API (sub-second response times)
- **Streamlit UI** — no frontend code needed; clean single-page interface

---

## Project Structure

```
Cold_Email_tool/
├── main.py              # Streamlit app entry point
├── chain.py             # LLM chain: job extraction + email writing
├── portfolio.py         # ChromaDB portfolio loader + similarity search
├── utils.py             # Text cleaning utilities
├── my_portfolio.csv     # Your portfolio projects (tech stack + URL)
├── cold_email.ipynb     # Notebook version for experimentation
└── vector_store/        # Persisted ChromaDB embeddings
```

---

## Setup & Installation

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/cold-email-generator.git
cd cold-email-generator
```

### 2. Install dependencies

```bash
pip install streamlit langchain langchain-groq langchain-community chromadb pandas
```

### 3. Configure environment variables

```bash
cp .env.example .env
# Add your Groq API key to .env
```

### 4. Add your portfolio

Edit `my_portfolio.csv`:
```csv
Tech Stack,Links
"Python, FastAPI, Firebase","https://github.com/you/project-1"
"React, Node.js","https://github.com/you/project-2"
```

### 5. Run the app

```bash
streamlit run main.py
```

---

## Usage

1. Open the app at `http://localhost:8501`
2. Paste a job posting URL (e.g., a Careers page or LinkedIn job)
3. Click **Submit**
4. The app extracts the job requirements and generates a cold email with your matching portfolio links embedded

---

## Environment Variables

| Variable | Description |
|----------|-------------|
| `GROQ_API_KEY` | Groq API key (get one at console.groq.com) |

---

## Screenshots

> _Add a screenshot of the Streamlit UI and a sample generated email here._

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| UI | Streamlit |
| LLM | Llama 3.1 70B (Groq) |
| Orchestration | LangChain |
| Vector Store | ChromaDB |
| Web Scraping | LangChain WebBaseLoader |

---

## License

MIT
