name = input("What is your name? ")
print("Hello " + name + ", welcome to AI engineering!")

question = input("Ask me something: ").lower()

if "return" in question:
    print("Returns are accepted within 7 days.")
elif "delivery" in question:
    print("Delivery takes 3-5 days.")
elif "learn" in question:
    print("Start with Python, then learn to use AI APIs.")
else:
    print("I don't know that yet.")
