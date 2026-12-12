# AI Customer Support Chatbot

A support chatbot that answers customer questions from a FAQ file. It runs fully on my laptop using Ollama.

![Chat page](c:\Users\Lenovo\Pictures\Screenshots\Screenshot.png)

## How it works
1. Every line of `faq.txt` is turned into an embedding (nomic-embed-text).
2. The customer's question is embedded too, and the 2 most similar FAQ lines are found (RAG).
3. Those lines go to a local LLM (gemma3:4b), which answers only from them.
4. If the FAQ doesn't cover the question, the bot says: Please contact our support team.

## Tech stack
Python, Ollama (gemma3:4b, nomic-embed-text), FastAPI, HTML, CSS, JavaScript

## Run it
1. Install Ollama, then run `ollama pull gemma3:4b` and `ollama pull nomic-embed-text`
2. Run `python -m pip install ollama fastapi uvicorn`
3. Run `python -m uvicorn lesson10:app --reload`
4. Open http://127.0.0.1:8000/app

## What I learned
Embeddings and RAG, prompt engineering (few-shot examples), building an API with FastAPI, Git and GitHub.

Built by Loki