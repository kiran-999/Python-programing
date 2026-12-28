#python AdditionCLA.py 10 11
#addition is : 21


import sys

def main():
    no1 = int(sys.argv[1])
    no2 = int(sys.argv[2])

    ans = no1 +no2

    print("addition is :", ans)

if __name__ == "__main__":
    main()