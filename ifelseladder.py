per=int(input("Enter your Percentage:"))

if((per>=75) ):
    print("Distinction")
elif((per>=70) and (per<75)):
    print("FirstClass")
elif((per>=65)and(per<70)):
    print("SecondClass")
elif((per>=60)and(per<65)):
    print("Pass")
else:
    print("Fail")