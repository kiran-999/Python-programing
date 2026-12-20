def main():
    data=[]

    size = int(input("enter number of elements:"))

    print("please enter the elements: ")

    for i in range(size):
        no=int(input())
        data.append(no)

    sum=0

    for x in data:
        sum = sum + x

    print("summation is:", sum)

if __name__ =="__main__":
    main()