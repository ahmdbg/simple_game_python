from guessNumber import guessNumber
from fizzBuzz import fizzBuzz
from todolist import todoList
from alphaCounter import alphaCounter
from rockPaperScissors import rockPaperScissors


while True:
    print("\n\n ----Welcome to the my game world----")

    print("1. Guess the Number")
    print("2. FizzBuzz Game")
    print("3. Todo list")
    print("4. Alphabet counter")
    print("5. Rock Paper Scissors")
    print("6. exit")

    model = input("Please select a game by entering the corresponding number: ")

    if model == "1":
        guessNumber()

    elif model == "2":
        fizzBuzz()

    elif model == "3":
        todoList()

    elif model == "4":
        alphaCounter()

    elif model == "5":
        rockPaperScissors()
    
    elif model == "6":
        print("Exiting the game world. Goodbye!")
        break

