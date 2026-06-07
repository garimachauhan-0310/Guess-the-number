import random

def game():
    secret_number = random.randint(1,100)
    print("✨WELCOME TO THE GAME✨")
    print("\nI have chosen a number between 1 to 100\n\nNow it is your turn to guess...")
    max_attempts = 7
    current_attempt = 0
    while current_attempt<max_attempts:
        try:
            print("Attempt : ",current_attempt+1)
            guess = int(input("Enter your guess : "))
            current_attempt+=1
            if guess==secret_number:
                print("\nWOW!! You guessed the correct number🎉🥳")
                break
            elif guess<secret_number:
                print("Too LOW!😢\n")
            elif guess>secret_number:
                print("Too HIGH!😢\n")
        except ValueError:
            print("Enter a valid number")
    else:
        print("\nOOPS you failed to guess😭\nThe number was ",secret_number)

def main():
    while True:
        game()
        ch = input("Would you like to play again (Yes/No):")
        if ch=="No":
            print("Thankyou for playing !!")
            break
main()