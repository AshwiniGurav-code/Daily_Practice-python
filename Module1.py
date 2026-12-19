import Arithmetic
def main():
    x=int(input("Enter 1st no:"))
    y=int(input("Enter 2nd no:"))

    ans=Arithmetic.add(x,y)
    print("Addition=",ans)

    ans1=Arithmetic.sub(x,y)
    print("Subtraction=",ans1)

if __name__ == "__main__":
    main()