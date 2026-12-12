print("Hi! Ask me anything. Type bye to stop.")

while True:
    question = input("You: ").lower()

    if "bye" in question:
        print("Bot: Bye!")
        break
    elif "return" in question:
        print("Bot: Returns are accepted within 7 days.")
    elif "delivery" in question:
        print("Bot: Delivery takes 3-5 days.")
    elif "payment" in question:
        print("Bot: We accept UPI and cards.")
    else:
        print("Bot: I don't know that yet.")
    
    