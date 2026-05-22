# ============================================================
#   DecodeLabs AI Internship — Project 1
#   Rule-Based AI Chatbot
#   Batch: 2026
# ============================================================

def get_response(user_input):
    """
    Core logic of the chatbot.
    Takes user input and returns the appropriate response
    using if-else decision making (rule-based AI).
    """

    msg = user_input.lower().strip()

    # --- Greetings ---
    greetings = ["hello", "hi", "hey"]
    if any(word in msg for word in greetings):
        return "Hello! Welcome to DecodeLabs Bot 🤖 How can I help you today?"

    # --- How are you ---
    elif any(word in msg for word in ["how are you"]):
        return "I'm doing great, thanks for asking! I'm just a program, but I work perfectly 😄"

    # --- What is AI ---
    elif any(word in msg for word in ["what is ai", "artificial intelligence"]):
        return (
            "Artificial Intelligence (AI) is the simulation of human intelligence in machines.\n"
            "I'm a simple example — I use if-else logic to understand and respond to you!"
        )

    # --- Help ---
    elif any(word in msg for word in ["help"]):
        return (
            "Sure! Here's what I can do:\n"
            "  - Greet you\n"
            "  - Tell you about AI\n"
            "  - Tell you a joke\n"
            "  - Tell you the current time\n"
            "  - Say goodbye\n"
            "Just type any of these topics!"
        )

    # --- Jokes ---
    elif any(word in msg for word in ["joke"]):
        return "Why do programmers prefer dark mode? Because light attracts bugs! 🐛😄"

    # --- Time ---
    elif any(word in msg for word in ["time"]):
        from datetime import datetime
        now = datetime.now().strftime("%H:%M:%S")
        return f"The current time is: {now} ⏰"

    # --- Bot name ---
    elif any(word in msg for word in ["your name", "who are you"]):
        return "I'm DecodeLabs Bot — a rule-based AI chatbot built with Python if-else logic! 🤖"

    # --- Exit commands ---
    elif any(word in msg for word in ["bye", "goodbye", "exit", "quit"]):
        return "EXIT"   # special signal to stop the loop

    # --- Default fallback ---
    else:
        return (
            f"I didn't quite understand '{user_input}'. 🤔\n"
            "Try: hello, help, joke, time, what is AI, or bye"
        )


def main():
    """
    Main function — runs the chatbot in a continuous loop.
    The loop keeps running until the user types an exit command.
    """

    print("=" * 50)
    print("   DecodeLabs Rule-Based Chatbot — Project 1")
    print("=" * 50)
    print("Type 'bye' or 'exit' to quit.\n")
    print("Bot: Hello! I'm DecodeLabs Bot 🤖 How can I help you?\n")

    # Continuous loop — keeps chatbot alive until user exits
    while True:
        user_input = input("You: ").strip()

        # Skip empty input
        if not user_input:
            print("Bot: Please type something!\n")
            continue

        response = get_response(user_input)

        # Check for exit signal
        if response == "EXIT":
            print("Bot: Goodbye! It was great talking to you. See you! 👋")
            print("=" * 50)
            break

        print(f"Bot: {response}\n")


# Entry point
if __name__ == "__main__":
    main()