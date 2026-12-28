import math
import sys
import os
import datetime




def main():
    no=0
    no= int(input("enter any number:"))
    if no<2:
        print("neither prime nor composite")

    else:
        no=0

        for i in range(2,no):
            if no % i == 0:
                no = 1
                break

        if no == 0:
            print("prime number")

        else:
            print("not a prime number")

if __name__ == "__main__":
    main()