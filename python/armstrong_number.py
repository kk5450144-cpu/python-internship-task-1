#armstrong number -> sum of the cubes of its digits is equal to the number itself
# Armstrong number -> sum of cubes of its digits is equal to the number itself

def is_armstrong_number(num):      #function to check if a number is an Armstrong number
    digits = str(num)               # Convert the number to a string 

    sum_of_cubes = sum(int(digit) ** 3 for digit in digits)  # Calculate the sum of the cubes of its digits

    return sum_of_cubes == num                      # Return True if the sum of cubes is equal to the original number


num = int(input("Enter a number: "))             # Prompt the user to enter a number

if is_armstrong_number(num):                      # Check if the number is an Armstrong number
    print(num, "is an Armstrong Number")          # Print the result
else:
    print(num, "is not an Armstrong Number")       # Print the result