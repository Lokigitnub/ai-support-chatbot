import ollama

SHOP_INFO = """You are a helpful assistant for an online fashion store.
Facts:
- Returns are accepted within 7 days.
- Delivery takes 3-5 days.
- We accept UPI and cards.
- New customers get 10% off their first order.
Rules: Reply in 1-2 short sentences. Use only these facts.
If the answer is not in the facts, say: please contact our support team."""

messages = [{"role": "system", "content": SHOP_INFO}]

print("Hi! Ask me anything. Type bye to stop.")

while True:
    question = input("You: ")

    if question.lower() == "bye":
        print("Bot: Bye!")
        break

    messages.append({"role": "user", "content": question})

    response = ollama.chat(model="gemma3:1b", messages=messages)
    answer = response["message"]["content"]

    messages.append({"role": "assistant", "content": answer})
    print("Bot:", answer)