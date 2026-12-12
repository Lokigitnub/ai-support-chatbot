import math
import ollama
from fastapi import FastAPI
from pydantic import BaseModel

EMBED_MODEL = "nomic-embed-text"
CHAT_MODEL = "gemma3:4b"

with open("faq.txt", encoding="utf-8") as f:
    chunks = [line.strip() for line in f if line.strip()]

chunk_vectors = ollama.embed(model=EMBED_MODEL, input=chunks)["embeddings"]


def similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))


def find_facts(question, top_n=2):
    q_vector = ollama.embed(model=EMBED_MODEL, input=question)["embeddings"][0]
    scored = [(similarity(q_vector, v), text) for v, text in zip(chunk_vectors, chunks)]
    scored.sort(reverse=True)
    return [text for score, text in scored[:top_n]]


app = FastAPI()


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "Support bot is running"}


@app.post("/chat")
def chat(body: Question):
    facts = find_facts(body.question)
    facts_text = "\n".join(facts)

    system_prompt = f"""You are a customer support assistant for an online fashion store.
Facts:
{facts_text}

Rules:
1. Answer ONLY using the facts above, in 1-2 short sentences.
2. If the facts answer the question, give ONLY the answer. Only if they do not answer it, reply exactly: Please contact our support team.
3. Never say you are an AI or a language model."""

    response = ollama.chat(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": body.question},
        ],
        options={"temperature": 0},
    )
    return {"answer": response["message"]["content"], "facts_used": facts}


from fastapi.responses import FileResponse


@app.get("/app")
def chat_page():
    return FileResponse("index.html")
