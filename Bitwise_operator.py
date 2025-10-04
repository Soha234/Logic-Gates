def Check_if_equal(num1, num2):
    if (num1 ^ num2 == 0):
        print("The numbers are equal")
    else:
        print("The numbers are not equal")

num1 = int(input("Enter a number: "))
num2 = int(input("Enter another number: "))

Check_if_equal(num1, num2)