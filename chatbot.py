responses = {
    "hi": "Hello!",
    "hello": "Hi!",
    "how are you": "I am doing well.",
    "what is your name": "I am CodeAlpha Bot.",
    "bye": "Goodbye!"
}

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("Bot:", responses["bye"])
        break

    print("Bot:", responses.get(user, "Sorry, I don't understand."))