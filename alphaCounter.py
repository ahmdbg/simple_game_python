def alphaCounter():
    print("Welcome to the Alphabet Counter!")

    text = input("Enter a string to count the letters: ")
    text = text.lower()

    letter_count = 0
    
    for char in text:
        if char.isalpha():
            letter_count += 1
    print(f"Total letters in the string: {letter_count}")

if __name__ == "__main__":
    alphaCounter()