import random

def guessNumber():
        while True:
            try:
                min_value = int(input("Enter the minimum value for the range: "))
                max_value = int(input("Enter the maximum value for the range: "))
                if min_value >= max_value:
                    print("Minimum value must be less than maximum value. Please try again.")
                    continue
                break
            except ValueError:
                print("Invalid input. Please enter integer values.")

        print("Welcome to the Guess the Number game!")
        number_to_guess = random.randint(min_value, max_value)
        attempts = 0
        while True:
            guess = int(input(f"Guess a number between {min_value} and {max_value}: "))
            attempts += 1
            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You've guessed the number {number_to_guess} in {attempts} attempts.")
                break

if __name__ == "__main__":
    guessNumber()
