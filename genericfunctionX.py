def addition(no1,no2):
    result=None
    result=no1+no2
    return result

def main():
    ans=addition(10,11)
    print(ans)

    ans=addition(10.2,11.5)
    print(ans)

    ans=addition("jay","ganesh")
    print(ans)


if __name__ =="__main__":
    main()