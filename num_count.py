def main():
    
    num = int(input("enter the number"))
    if num ==0:
        count = 1
    else:
        count= len(str(num))

    print("number of digits in the number is:", count)

if __name__=="__main__":
    main()