import ollama

with open("faq.txt", encoding="utf-8") as f:
    facts = f.read()

SHOP_INFO = f"""You are a customer support assistant for an online fashion store.
Here are ALL the facts you know:
{facts}

Rules:
1. Answer ONLY using the facts above, in 1-2 short sentences.
2. If the facts do not cover the question, say exactly: Please contact our support team.
3. Never say you are an AI or a language model.

Examples:
Customer: do you sell cars?
Assistant: Please contact our support team.
Customer: what is your phone number?
Assistant: Please contact our support team.
Customer: how long is delivery?
Assistant: Delivery takes 3-5 days."""

messages = [{"role": "system", "content": SHOP_INFO}]

print("Hi! Ask me anything. Type bye to stop.")

while True:
    question = input("You: ")

    if question.lower() == "bye":
        print("Bot: Bye!")
        break

    messages.append({"role": "user", "content": question})

    response = ollama.chat(
        model="gemma3:4b",
        messages=messages,
        options={"temperature": 0},
    )
    answer = response["message"]["content"]

    messages.append({"role": "assistant", "content": answer})
    print("Bot:", answer)