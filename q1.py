def factorial(x):
    if x == 0 or x == 1:
        return 1
    return x * factorial(x - 1)

num = int(input("Enter the number for the factorial: "))
print(f"{num}! = {factorial(num)}")