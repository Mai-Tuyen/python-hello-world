# try:
#     print(text)
# except:
#     print("Error")
try:
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter another number: "))
    result = num1 / num2
    print(f"result: {result}")
except ZeroDivisionError:
    print("Division by zero")
except ValueError:
    print("Invalid input")
except:
    print("Something went wrong")
