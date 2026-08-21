'''COSC 1315 – Introduction to Computer Programming
12-05-2025
Desc:
This project is a functioning Dynamic Q&A Chatbot (With 5 bonus features). 
This progra is meant to be a functioning chatbot. It is meant to ask questions, validate the user inputs, and create a final output message.'''


import datetime
import random

#First bonus feature!: Color constants for terminal output
BLUE = '\033[94m'
RESET = '\033[0m'

#Here we define functions to ask questions and validate input

def ask(prompt):
    """Ask a question, allow 'exit', and reject empty input."""
    while True:
        answer = input(prompt).strip()

        if answer.lower() == "exit":
            print("Goodbye! Thanks for chatting.")
            quit()

        if answer == "":
            print("Please type something, or 'exit' to quit.")
        else:
            return answer


def ask_choice(prompt, valid_choices):
    """Ask for a choice from a list like ['A','B','C','D'] or ['yes','no']."""
    valid_lower = [v.lower() for v in valid_choices]
    while True:
        choice = ask(prompt)
        if choice.lower() not in valid_lower:
            print("Invalid choice. Please try again.")                          #In addition we have an input validation!!
        else:
            
            if choice.lower() in ["yes", "no"]:
                return choice.lower()
            return choice.upper()


#This is the start of the main program, this is the users begininning interaction by selecting a mood and being greeted.

print("=== Welcome to LogicFlow Chatbot ===")
now = datetime.datetime.now()
print("Date/Time:", now.strftime('%m-%d-%Y %I:%M %p'))

# Simple chatbot mood selection

moods = ["cheerful", "sleepy", "focused", "calm"]
chatbot_mood = random.choice(moods)
print("Chatbot mood:", chatbot_mood)
print("Type 'exit' at ANY time to quit.\n")

#This section just asks the user for their name and stores it in a variable.

name = ask("Q1) What is your name? ")

#This section displays a menu of options for the user to choose from.

print("\nQ2) What would you like to do today?")
print("   [A] Get career advice")
print("   [B] Hear a motivational quote")
print("   [C] Learn a fun fact")
print("   [D] Ask a random question")

menu_choice = ask_choice("Choose an option (A–D): ", ['A', 'B', 'C', 'D'])
print("You picked option", menu_choice + ".\n")

#This section asks the user for their preferred response style.

print("Q3) What response style do you prefer?")
print("   simple  - Short and to the point")
print("   detailed - More explanation")
print("   funny   - Light and playful")

response_style = ask_choice(
    "Type simple, detailed, or funny: ",
    ['simple', 'detailed', 'funny']
).lower()

#This section asks the user for their current energy level on a scale of 1 to 10.

while True:
    energy_str = ask("Q4) On a scale of 1–10, what's your energy level right now? ")
    if not energy_str.isdigit():
        print("Please enter a number between 1 and 10.")
        continue

    energy = int(energy_str)
    if 1 <= energy <= 10:
        break
    else:
        print("Energy must be between 1 and 10. Try again.")

#This section confirms if the user is ready for the chatbot to generate a response.

confirm = ask_choice(
    "Q5) Ready for me to generate your response? (yes/no): ",
    ['yes', 'no']
)

if confirm == "no":
    print("\nNo problem, " + name + ". You can run the chatbot again anytime.")
    quit()

#This section builds the final output message based on user inputs.

print("\n========== FINAL RESPONSE ==========")

# Energy reaction input

if energy >= 8:
    energy_reaction = "You seem full of energy today."
elif energy >= 4:
    energy_reaction = "You have a solid amount of energy."
else:
    energy_reaction = "Your energy is low, so we will keep things relaxed."

print(energy_reaction)
print()

# Build base message depending on menu_choice

if menu_choice == 'A':
    base = f"{name}, here's some career advice for you:"
elif menu_choice == 'B':
    base = f"{name}, here's a motivational quote:"
elif menu_choice == 'C':
    base = f"{name}, here's a fun fact:"
else:  # 'D'
    base = f"{name}, here's a random question to think about:"

# Adjust by response_style and menu_choice

if menu_choice == 'A':                                                                  # Career Advice
    options = {
        "simple": "Choose one skill to improve this month. Small progress adds up.",
        "detailed": (
            "1) Identify a skill that aligns with your long-term goals.\n"
            "2) Spend 15–20 minutes daily practicing or learning it.\n"
            "3) Track your progress each week to stay consistent."
        ),
        "funny": "Career tip: chase your dreams, but check the traffic first."
    }

elif menu_choice == 'B':                                                                # Motivational Quote
    options = {
        "simple": "You are stronger than you think.",
        "detailed": (
            "Success is not final, failure is not fatal: "
            "it is the courage to continue that counts."
        ),
        "funny": (
            "Believe in yourself, unless you're microwaving a fork. "
            "Then rethink your choices."
        )
    }

elif menu_choice == 'C':                                                                # Fun Fact
    options = {
        "simple": (
            "Honey never spoils. Archaeologists found 3,000-year-old honey "
            "that was still edible."
        ),
        "detailed": (
            "Did you know that octopuses have three hearts? "
            "Two pump blood to the gills and one pumps it to the rest of the body."
        ),
        "funny": "Fun fact: ducks have regional accents. Some quack with style."
    }

else:                                                                                  # Random Question
    options = {
        "simple": "If you could instantly master one skill, what would it be?",
        "detailed": (
            "If you had to teach a one-hour class with no preparation, "
            "what topic could you confidently teach and why?"
        ),
        "funny": "If animals could talk, which species would be the most sarcastic?"
    }

detail_part = options[response_style]

print(base)
print(detail_part)

# Random Thank-You Message (New Bonus Feature!!!)
thank_you_msgs = ["Thank you.", "Come again.", "We appreciate you.", "Goodbye for now."]
print("\n" + random.choice(thank_you_msgs))

#Conversation Summary (Reprint Bonus Feature!!!!)

def print_summary():
    """Print a colorized summary of the conversation."""
    print(BLUE + "\n========== CONVERSATION SUMMARY ==========" + RESET)
    print("Name:                  ", name)
    print("Menu choice (A–D):     ", menu_choice)
    print("Response style:        ", response_style)
    print("Energy level:          ", energy)
    print("Confirmed:             ", confirm)

# First summary print

print_summary()

# Reprint Summary loop (Bonus Feature!!!!!)

while True:
    again = ask("Print the summary again? (y/n): ").lower()
    if again != 'y':
        break
    print_summary()

print("\nProgram complete. Goodbye, " + name + ".")

