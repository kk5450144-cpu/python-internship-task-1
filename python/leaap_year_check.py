#code to check the leap year
year=int(input("enter the year: "))
if (year % 4==0 and year % 100!=0) or (year % 400==0): #year is divided by 4 but not by 100, or divided by 400 is a condition
    print(year,"is a leap year") #if condition is true then this line will be printed
else:
    print(year,"is not a leap year") #otherwise this line will be printed