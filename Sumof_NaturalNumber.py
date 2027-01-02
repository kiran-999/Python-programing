def sum(A):
    iSum=0
    for i in range(1,A+1):
        iSum = iSum + 1
    return iSum

def main():
    iRet = sum(5)
    print("sum is : ", iRet)

if __name__ == "__main__":
    main()