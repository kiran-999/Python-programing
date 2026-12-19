def area (Radius,PI=3.14):
    result=None
    result=PI*Radius*Radius
    return result    

def main():
    ans=area(10.5)  #->default arguemnt
    print(ans)

    ans=area(10.5,7.5)  #->positional argument
    print(ans)

    
if __name__ == "__main__":
    main()