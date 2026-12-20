def checkeven(no):
    return (no % 2 ==0)

def increment(no):
    return no + 1

def main():
    Data = [1,2,3,4,5,6]
    print("input data:", Data)

    Fdata = list(filter(checkeven, Data))
    print("Data after filter:", Fdata)

    Mdata = list(map(increment, Fdata))
    print("Data after map:", Mdata)

    if __name__ == "__main__":
        main()
