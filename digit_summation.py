def main():
    
    Data=[]
    size = int(input("enter the number: "))
    print("enter the number: ")

    for i in range(size):
        no = int(input())
        Data.append(no)

    sum=0.0

    for x in Data:
        sum = sum + x

    print("sum of digits in number is :", sum)

if __name__ == "__main__":
    main()