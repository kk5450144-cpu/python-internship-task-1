#palindrome -> the word which look same when read from front and back
word= input("enter the word: ") #here we get input from user and store it
reversed_word= word[::-1] #here we reverse the word using slicing
if word==reversed_word: #here we check if the word is same as reversed word or not
    print("the word is a palindrome")  # if word is same then this line will be printed
else:
    print("the word is not a palindrome") # not a palindrome 