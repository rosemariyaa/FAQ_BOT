# FAQ Bot - Vector DB & FAISS (Without LLM)

A simple FAQ chatbot that uses **Sentence Transformers** and **FAISS** for semantic search — no LLM required.

## How It Works

1. Loads FAQ data from a CSV file
2. Converts questions to vector embeddings using `all-MiniLM-L6-v2`
3. Stores embeddings in a FAISS index for fast similarity search
4. When a user asks a question, finds the closest FAQ match and returns the answer

## Tech Stack

- **Sentence Transformers** – `all-MiniLM-L6-v2` for embeddings
- **FAISS** – Facebook's vector similarity search
- **Gradio** – Web UI
- **Pandas** – Data handling

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python app.py
```

This will launch a Gradio web interface. Use the share link to access it from anywhere.

## CSV Format

The bot reads from `csv.csv` with two columns:

| Question | Answer |
|----------|--------|
| What is your company? | We are a ... |
| How do I contact support? | Email us at ... |

## Sample Questions

- What is your return policy?
- How do I reset my password?
- Do you ship internationally?
- What payment methods do you accept?

## Project Structure

```
FAQ BOT/
├── app.py              # Main application
├── csv.csv             # FAQ data
├── requirements.txt    # Dependencies
└── README.md           # This file
```

## License

MIT
"# FAQ-BOT---Using-only-Vector-DB-and-FAISS-Without-LLM-" 
"# FAQ_BOT" 
