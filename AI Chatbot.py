import datetime
import random
import time

# User Information

name = input("Enter your name: ").strip().title()
hour = datetime.datetime.now().hour

if 5 <= hour < 12:
    greeting = "Good Morning"
elif 12 <= hour < 17:
    greeting = "Good Afternoon"
elif 17 <= hour < 20:
    greeting = "Good Evening"
else:
    greeting = "Good Night"

print(f"\n{greeting}, {name}!")
print("Welcome to AI Study Buddy 🤖")
print("Type 'bye' anytime to exit.\n")

# Bot Responses

responses = {
    "hello": [
        "Hello!",
        "Hi there!",
        f"Hi {name}, nice to see you!"
    ],

    "how are you": [
        "I'm doing great!",
        "I'm fine. Thanks for asking!",
        "Always ready to help!"
    ],

    "who are you": [
        "I'm your AI Study Buddy.",
        "I'm a Python chatbot created to help you learn."
    ],

    "motivate me": [
        "Success comes from consistency.",
        "Every error teaches you something new.",
        "Keep coding. Every project makes you better."
    ],

    "python": [
        "Python is beginner-friendly and very powerful.",
        "Practice Python daily to improve."
    ],

    "thank": [
        "You're welcome!",
        "Happy to help!",
        "Anytime!"
    ]
}

# Mood Detection

sad_words = ["sad", "upset", "depressed", "tired", "cry", "bad"]
happy_words = ["happy", "great", "awesome", "good", "excited"]

# Jokes

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why do Python developers wear glasses? Because they can't C.",
    "Debugging: Being the detective in a crime movie where you're also the criminal."
]

# Chat History

chat_history = []

question_count = 0

# Typing Function

def bot_says(message):
    print("\nBot is typing...", end="")
    time.sleep(1)
    print("\rBot:", end=" ")

    for ch in message:
        print(ch, end="", flush=True)
        time.sleep(0.02)

    print()

# Main Chatbot Logic

while True:

    user = input(f"\n{name}: ").lower().strip()
    question_count += 1

    chat_history.append(f"{name}: {user}")

    if user == "bye":
        bot_says(f"Goodbye {name}! Keep Learning. 👋")
        break

    elif "time" in user:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        bot_says(f"The current time is {current_time}")

    elif "date" in user:
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        bot_says(f"Today's date is {current_date}")

    elif "joke" in user:
        bot_says(random.choice(jokes))

    elif any(word in user for word in sad_words):
        bot_says("I'm sorry you're feeling that way. Take a short break and keep believing in yourself.")

    elif any(word in user for word in happy_words):
        bot_says("That's wonderful! Keep smiling and keep learning.")

    else:
        found = False

        for key in responses:
            if key in user:
                bot_says(random.choice(responses[key]))
                found = True
                break

        if not found:
            bot_says("Sorry, I don't know that yet. I'm still learning.")

    print(f"Questions Asked: {question_count}")


# Chat Summary

print("\n------ Chat Summary ------")
for msg in chat_history:
    print(msg)

print("\nTotal Questions:", question_count)
print("Thank you for using AI Study Buddy!")