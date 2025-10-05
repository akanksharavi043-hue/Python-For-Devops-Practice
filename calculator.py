# MAKING A BASIC CALCULATOR USING PYTHON

num1=int(input("Enter the first number :"))      #TYPE CASTING
num2=int(input("Enter the second number :"))

print(type(num1))
print(type(num2))

choice= input("Enter operation you would like to perform : (options + , - , *, /, % )")

if choice == "+":
    sum_of_num= num1 + num2 
    print("Sum of two numbers:", sum_of_num)

elif choice == "-":
    diff_of_num= num1 - num2 
    print("Difference of two numbers:", diff_of_num)

elif choice == "*":
    product_of_num= num1 * num2 
    print("Product of two numbers:", product_of_num)

elif choice == "/":
    div_of_num= num1 / num2 
    print("Division of two numbers:", div_of_num)

elif choice == "%":
    rem_of_num= num1 % num2 
    print("Remainder of two numbers:", rem_of_num)

else:
    print("INVALID CHOICE")



print("***END***")


