#Main

def main():
        symbol = input("Please enter in what type of calculation you would like to do:".lower().strip())
        number_1_str = input("Please enter the first number in the calculation:".lower().strip())
        number_2_str = input("Please enter the second number in the calculation:".lower().strip())
        number_1_float = float(number_1_str)
        number_2_float = float(number_2_str)
        if symbol == "*" or symbol == "multiplication":
            total = number_1_float * number_2_float
        elif symbol == "/" or symbol == "division":
            total = number_1_float / number_2_float
        elif symbol == "-" or symbol == "subtraction":
            total = number_1_float - number_2_float
        elif symbol == "+" or symbol == "addition":
            total = number_1_float + number_2_float
        else:
            print("The symbol or word you entered wasn't a valid one. Please re-enter.")
            print("Hit enter to continue.")

        print(total)

if __name__ == "__main__":
    main()
