number=int(input("Write a number: "))

original_number=number
reversed_number=0

while number>0:
    digit=number%10
    reversed_number=reversed_number*10+digit
    number//=10

if reversed_number==original_number:
    print(original_number, " is a palindrome number.")
else:
    print(original_number, " is not a palindrome number.")