

def devide():
    try:
        num1 = int(input("Enter first number : "))
        num2 = int(input("Enter second number : "))

        result = num1 / num2

    except ValueError as error:
        print(f"WPlease enter numbers only!  ---> {error}")
    except ZeroDivisionError as error:
        print(f"You cannot divide by zero!   ----> {error}")
    else:
        print(f"result : {result}")
    finally:
        print("Operation finished!")


def age():
    try:
        age = int(input("Enter your age : "))

        if age < 0:
            raise ValueError("Age can not be negetive")

    except ValueError as error:
        print(f"Age can not be str -----> {error}")

    else:
        print(age)
    finally:
        print("func finished")


age()
