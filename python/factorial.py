# factorial using for loop
n=int(input("enter the number :"))
fact=1  #factorial starting value
for i in range(1,n+1):  # looping through 1 to n
    fact=fact*i  # calculating factorial
    print("factorial of",n,"is", fact)


