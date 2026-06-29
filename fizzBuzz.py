def fizzBuzz():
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

    print("Welcome to the FizzBuzz Game!")
    for i in range(min_value, max_value + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
           pass

if __name__ == "__main__":  
    fizzBuzz()
