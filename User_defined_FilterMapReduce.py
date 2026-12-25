def main():
    count=int(input("Enter the number of elements:"))
    data=[]
    for i in range(count):
        data.append(int(input("Enter the elements:")))

    print("Input data:", data)


if __name__ == "__main__":
    main()