import ollama

print("Hi! Ask me anything. Type bye to stop.")

while True:
    question = input("You: ")

    if question.lower() == "bye":
        print("Bot: Bye!")
        break

    response = ollama.chat(
        model="gemma3:1b",
        messages=[{"role": "user", "contet": question}],
    )
    print("Bot:", response["message"]["content"])