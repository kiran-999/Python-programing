def checkeven(no):
    return (no % 2 ==0)

def increment(no):
    return no+1

def addition(a, b):
    return a+b

def filter(task, elements):
    result=[]

    for i in elements:
        Ret=task(i)
        if Ret == True:
            result.append(i)

    return result

def map(task, elements):
    result=[]

    for i in elements:
        Ret=task(i)
        result.append(Ret)

    return result

def reduce(task, elements):
    Ret =0 

    for i in elements:
        Ret = task(Ret, i)

    return Ret



def main():
    count=int(input("Enter the number of elements:"))
    data=[]
    for i in range(count):
        data.append(int(input("Enter the elements:")))
    print("Input data:", data)

    fdata=list(filter(checkeven, data))
    print("Filtered data:", fdata)

    mdata=list(map(increment, fdata))
    print("Mapped data:", mdata)

    rdata=reduce(addition, mdata)
    print("Reduced data:", rdata)


if __name__ == "__main__":
    main()