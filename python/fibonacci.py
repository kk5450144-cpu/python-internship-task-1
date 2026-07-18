# generating first n numbers of fibonacci series
# fibonacci series is a sequence of number where each number is the sum of two numbers 
n=int(input("enter the number of terms: "))
a=0  
b=1
print("fibonacci series is:")
for i in range(n):
    print(a)
    c=a+b   # here it add a and b
    a=b     # here it change the value of a 
    b=c     # here it change the value of b so that this will keep moving
