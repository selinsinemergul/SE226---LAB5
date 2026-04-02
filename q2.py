def factorial(x):
    if x == 0 or x == 1:
        return 1
    return x * factorial(x - 1)


def exp_x(x, n):
    term = lambda x, i: (x ** i) / factorial(i)

    total = 0
    i = 0
    while i < n:
        total += term(x, i)
        i += 1

    return total


x = float(input("Enter the value of x: "))
n = int(input("How many terms will be calculated?: "))

result = exp_x(x, n)
print("Result:", result)