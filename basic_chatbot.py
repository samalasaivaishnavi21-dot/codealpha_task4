def basic_chatbot():
    print("Welcome to Chatbot: Type something")

    while True:
        user_inp = input("You : ").lower()

        if user_inp == "hello":
            print("Chatbot: Hi!")
        elif user_inp == "how are you":
            print("Chatbot: I'm fine, thanks!")
        elif user_inp == "bye":
            print("Chatbot: Goodbye!")
            break
        else:
            print("Chatbot: Sorry, I don't understand that.")
basic_chatbot()
