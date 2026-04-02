total = 0

def harmonic_series(n):
    """
This function calculates the series using recursion.

It first calls itself with n-1.
Then it adds the current term.

If n is odd, it adds +1/n.
If n is even, it adds -1/n.

The result is stored in a global variable.
The function does not return anything.
"""
    global total

    if n == 0:
        return

    harmonic_series(n - 1)

    if n % 2 == 1:
        total += 1 / n
    else:
        total -= 1 / n

n = int(input("Enter the value of n: "))
harmonic_series(n)
print("Result:", total)