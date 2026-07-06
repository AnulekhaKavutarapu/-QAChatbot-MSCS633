# Q&A Chatbot Application
# MSCS-633-M50 Advanced Artificial Intelligence
# Hands-On Assignment 3
# University of the Cumberlands, Summer 2026
#
# This program creates a simple terminal chatbot using ChatterBot.
# The bot learns from built in English conversation data and
# responds to user input in real time.

from chatterbot import ChatBot          # main chatbot engine
from chatterbot.trainers import ChatterBotCorpusTrainer  # trainer for corpus data


def create_chatbot():
    """
    Create and return a ChatterBot instance.
    The bot uses an SQLite database to store conversation data.
    """

    # create a chatbot named 'AI Assistant'
    # database_uri tells it where to store learned conversations
    chatbot = ChatBot(
        "AI Assistant",
        database_uri="sqlite:///chatbot_db.sqlite3"
    )

    return chatbot


def train_chatbot(chatbot):
    """
    Train the chatbot using the built in English corpus data.
    This includes greetings, conversations, and general knowledge.
    """

    # create a corpus trainer that uses prebuilt conversation data
    trainer = ChatterBotCorpusTrainer(chatbot)

    # train on the full English language corpus
    # this includes greetings, small talk, and common Q&A
    trainer.train("chatterbot.corpus.english")

    print("Training complete!")


def chat(chatbot):
    """
    Run the main chat loop where the user talks to the bot.
    Type 'quit' or 'exit' to stop the conversation.
    """

    # print a welcome message
    print()
    print("=" * 50)
    print("       Q&A Chatbot Application")
    print("=" * 50)
    print()
    print("Start chatting with the bot!")
    print("Type 'quit' or 'exit' to end the conversation.")
    print()

    # keep the conversation going until the user wants to stop
    while True:
        # get input from the user
        try:
            user_input = input("user: ")
        except (KeyboardInterrupt, EOFError):
            # handle Ctrl+C or unexpected input
            print("\nGoodbye!")
            break

        # check if the user wants to quit
        if user_input.lower().strip() in ["quit", "exit", "bye"]:
            print("bot: Goodbye! Have a great day!")
            break

        # skip empty inputs
        if not user_input.strip():
            continue

        # get a response from the chatbot
        response = chatbot.get_response(user_input)

        # print the bot's response
        print(f"bot: {response}")


def main():
    """
    Main function that sets up and runs the chatbot.
    """

    print("Setting up the chatbot...")

    # create the chatbot
    chatbot = create_chatbot()

    # train it with English conversation data
    train_chatbot(chatbot)

    # start the conversation loop
    chat(chatbot)


# only run if this file is executed directly
if __name__ == "__main__":
    main()