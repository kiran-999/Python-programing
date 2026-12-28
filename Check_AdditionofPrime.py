
import sys
import time
from itertools import combinations


def is_prime(no):
    if no < 2:
        return False

    for i in range(2, int(no ** 0.5) + 1):
        if no % i == 0:
            return False

    return True


def main():

    start_time = time.perf_counter()

    if len(sys.argv) != 2:
        print("Usage: python PrimeAdditionAutomation.py <number>")
        return

    total = int(sys.argv[1])

    if total <= 0:
        print("Please enter a positive number.")
        return

    count = len(str(total))

    primes = [
        n for n in range(2, total + 1)
        if is_prime(n)
    ]

    found = False

    for group1 in combinations(primes, count):

        no1 = sum(group1)

        if no1 >= total:
            continue

        remaining = [
            n for n in primes if n not in group1
        ]

        for group2 in combinations(remaining, count):

            no2 = sum(group2)

            if no1 + no2 == total:

                print("\nPrime Group 1:", group1)
                print("No1 =", no1)

                print("\nPrime Group 2:", group2)
                print("No2 =", no2)

                print("\nFinal Addition:", no1, "+", no2, "=", total)

                found = True
                break

        if found:
            break

    if not found:
        print("No valid combination found.")

    end_time = time.perf_counter()

    print("\nExecution time: {:.6f} seconds".format(
        end_time - start_time
    ))


if __name__ == "__main__":
    main()
