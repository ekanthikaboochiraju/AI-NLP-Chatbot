import json
import random

# Load chatbot data
with open('intents.json') as file:
    data = json.load(file)

print("AI Chatbot Started! (type quit to stop)")

while True:
    user = input("You: ").lower()

    # Exit condition
    if user == "quit":
        print("Bot: Goodbye!")
        break

    found = False

    # Check user input with patterns
    for intent in data["intents"]:
        for pattern in intent["patterns"]:
            if user == pattern.lower():
                print("Bot:", random.choice(intent["responses"]))
                found = True

    # If input not found
    if not found:
        print("Bot: Sorry, I don't understand.")