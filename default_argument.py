def area (Radius,PI):
    result=None
    result=PI*Radius*Radius
    return result    

def main():
    ans=area(10.5,3.14)     #->positional argument
    print(ans)
    ans=area(PI=3.14,Radius=10.5)       #->keyword argument
    print(ans)

if __name__ == "__main__":
    main()