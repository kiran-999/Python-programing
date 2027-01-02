def odd(A):
    for i in range(1,A+1):
        if (i % 2) == 1:
            print(i)

def main():
    odd(100)

if __name__ == "__main__":
    main()