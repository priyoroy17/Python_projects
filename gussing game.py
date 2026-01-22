
num=50
guess = -1
attempt = 0
balance = 3000
max_attempts = 10  # Set a maximum number of attempts

while guess != num and attempt < max_attempts:
    try:
        guess = int(input("Guess a number between 1 and 100: "))
        
        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
            continue

        attempt += 1
        balance -= 10

        if guess < num:
            print("Your guess is too low.")
        elif guess > num:
            print("Your guess is too high.")
        else:
            print(f"You guessed it right after {attempt} attempts!")
            break

        # Provide feedback about the balance
        if balance <= 0:
            print("You have no more money left! Game over.")
            break
        else:
            print(f"Your balance is now {balance}.")

    except ValueError:
        print("Invalid input! Please enter a valid number.")

# Check if the balance is zero after the loop ends
if balance <= 0:
    print("Game over! You have no more money.")
else:
    print(f"Your final balance is {balance}.")