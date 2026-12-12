faq = {
    "return": "Returns are accepted within 7 days.",
    "delivery": "Delivery takes 3-5 days.",
    "payment": "We accept UPI and cards.",
    "offer": "Get 10% off on your first order.",
}

print("Hi! Ask me anything. Type bye to stop.")

while True:
    question = input("You: ").lower()

    if "bye" in question:
        print("Bot: Bye!")
        break

    reply = "I don't know that yet."
    for keyword in faq:
        if keyword in question:
            reply = faq[keyword]

    print("Bot:", reply)