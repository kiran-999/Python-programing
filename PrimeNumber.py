
no = int(input("Enter a number: "))

if no < 2:
    print("Neither prime nor composite")

else:
    flag = 0

    for i in range(2, no):
        if no % i == 0:
            flag = 1
            break

    if flag == 0:
        print("Prime number")
    else:
        print("Non-prime number")
