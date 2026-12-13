import random
def chatbot():
    print("="*45)
    print(" WELCOME TO PYTHON CHATBOT")
    print("="*45)
    print("Bot: Hello! I am your virtual assistant.")
    print("Bot: You can ask me simple questions.")
    print("Bot: Type 'help' to see what I can answer.")
    print("Bot: Type 'bye' to exit.")
    print("-" *45)
    while True:
        user=input("\nYou: ").lower().strip()
        if user in ["hello","hi","hey"]:
            replies = [
                "Hi! Nice to meet you.",
                "Hello! How can i help you?",
                "Hey! Welcome to my chatbot."
            ]
            print("Bot:",random.choice(replies))
        elif user=="how are you":
            print("Bot: I am doing great! Thanks for asking.")
        elif user in ["what is your name", "your name"]:
            print("Bot: I am Python Bot, your virtual assistant.")
        elif user in ["who created you", "Who made you"]:
            print("Bot: I was created using Python Programming.")
        elif user in ["what can I do", "Your features"]:
            print("Bot: I can chat with you and answer simple questions.")
        elif user in ["good morning", "Morning"]:
            print("Bot: Good Morning! Have a wonderful day.")
        elif user in ["good afternoon"]:
            print("Bot: Good Afternoon! How is your day going?")
        elif user in ["good evening"]:
            print("Bot: Good evening! Nice to see you.")
        elif user in ["thank you", "thanks"]:
            print("Bot: You're most welcome")
        elif user == "help":
            print("\nBot: Here are some things you can ask me:")
            print("1. Hello")
            print("2. How are you")
            print("3. What is your name")
            print("4. Who created you")
            print("5. What can you do")
            print("6. Good morning")
            print("7. Tell me a joke")
            print("8. Thanks")
            print("9. Bye")
        elif user== "tell me a joke":
             jokes = [
                 "Why did the computer go to the doctor? Because it had a virus!",
                 "Why do programmers prefer dark mode? Because light attracts bugs!",
                 "Why was the computer cold? Because it left its windows open!"
             ]
             print("Bot: ",random.choice(jokes))
        elif user in ["bye","exit","quit"]:
             print("Bot: Goodbye! It was nice chatting with you.")
             print("Bot: Have agreat day! ")
             break
        else:
             print("Bot: Sorry, I don't understand that.")
             print("Bot: Type 'help' to see what I can answer.")
    print("\nChat session ended. Thank you!")
chatbot()
             
                 
                
            
                
                
