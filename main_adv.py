import random

def get_input(prompt, default):
    """Get user input, return default if blank."""
    value = input(prompt).strip()
    return value if value else default

def play_game():
    noun = get_input("Enter a noun (e.g., Alex): ", "Someone")
    verb1 = get_input("Enter a verb (base form, e.g., run): ", "run")
    verb2 = get_input("Enter an activity (e.g., dancing): ", "dancing")
    adjective = get_input("Enter an adjective (e.g., big): ", "nice")

    templates = [
        "Hi, my name is {noun}! I like to {verb1}, and I am very fond of {verb2}. I live in a {adjective} house.",
        "{noun} is my name. I often {verb1} and sometimes {verb2}, especially in my {adjective} house.",
        "Everyone calls me {noun}. My favorite thing is to {verb1}, but I also enjoy {verb2}. My {adjective} house is where it all happens!",
    ]

    story = random.choice(templates).format(
        noun=noun, verb1=verb1, verb2=verb2, adjective=adjective
    )

    
    print("\nYour Mad Lib Story: ")
    print(story, "\n")
    

def main():
    print(" Welcome to the Mad Libs Game! \n")
    while True:
        play_game()
        again = input("Play again? (yes/no): ").strip().lower()
        if again != "yes":
            print("\nThanks for playing!")
            break

if __name__ == "__main__":
    main()
