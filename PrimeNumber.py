import math

def is_prime(n: int) -> bool:
    n= int(input("Enter a number to check if it is prime: "))
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    limit = math.isqrt(n)
    for i in range(5, limit + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True

# Add these lines at the bottom (not indented) to actually run and see output:
#print(is_prime(25))  # Output: False
#print(is_prime(29))  # Output: True
