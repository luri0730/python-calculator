def main():
    while True:

        #Enter the first number
        while True:
            try:
                num1 = float(input("Enter the first number: "))
                break
            except ValueError:
                print("Please enter a number.")

        #Enter the sign
        while True:
                sign = input("Enter the sign (+, -, *, /): ")
                if sign in ['+', '-', '*', '/']:
                    break
                else:
                    print("Please enter +, -, * or /.")

        #Enter the second number
        while True:
            try:
                num2 = float(input("Enter the second number: "))
                break
            except ValueError:
                print("Please enter a number.")


        #Calculate
        if sign == '+':
            result = num1 + num2

        elif sign == '-':
            result = num1 - num2

        elif sign == '*':
            result = num1 * num2

        elif sign == '/':
            if num2 == 0:
                result = "Cannot divide by zero"
            else:
                result = num1 / num2

        else:
            result = "Please enter +, -, * or /"

        print("Your result is:", round(result, 3))

        again = input("Do you want to calculate again? (y/n): ")

        if again == 'n':
            print('Calulator closed.')
            break



if __name__ == "__main__":
    main()