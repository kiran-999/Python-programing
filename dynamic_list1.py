def main():
    data=[]

    size = int(input("enter number of elements:"))

    print("please enter the elements: ")

    for i in range(size):
        no=int(input())
        data.append(no)


    print("user entered data:", data)

if __name__ =="__main__":
    main()