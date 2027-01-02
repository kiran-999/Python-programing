def even(A):
    for i in range(1,A+1):
        if (i % 2) == 0:
            print(i)

def main():
    even(100)

if __name__ == "__main__":
    main()