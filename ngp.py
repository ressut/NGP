# Start the program and welcoming message

print("\nWelcome to the number guess program or NGP!")
print("\nI am going to guess the number you are thinking!")
print("\nThe number needs to be between 1 and 1000!")
print("\nAnd you will have to answer with lower or higher so I know when I am getting closer to the number you picked!")
print("\nNow pick any number and memorize it!")

# Begin the program functions

def binary_search():
    lower = 1
    higher = 1000
    while True:
        guess = (lower + higher) // 2  # Always calculates the halfway point
        ask = input(f"\nIs it {guess}? (lower/higher/correct): ").strip().lower()
        
        if ask == "correct":
            print(f"\nYay! I guessed your number: {guess}")
            break
        elif ask == "lower":
            higher = guess - 1
        elif ask == "higher":
            lower = guess + 1
        else:
            print("Please answer with 'lower', 'higher', or 'correct'")
binary_search()
