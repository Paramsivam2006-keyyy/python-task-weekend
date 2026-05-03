#1.Spy no input:123

num= int(input("Enter a number: "))

temp = num
sum_digits = 0
product_digits = 1

while temp > 0:
    digit = temp % 10          
    sum_digits += digit
    product_digits *= digit
    temp = temp // 10

if sum_digits == product_digits:
    print(num, "is a Spy Number")
else:
    print(num, "is NOT a Spy Number")

#Harshad Number i/p : 18

num =int(input("Enter a number : "))

temp = num
sum_digits = 0

while temp > 0:
    digit = temp % 10
    sum_digits += digit
    temp = temp // 10

if num % sum_digits == 0:
    print(num, "is a Harshad Number")
else:
    print(num, "is Not a Harshad Number")


#3.Armsstrong Number 153 :
num = 153

temp = num
sum_digits = 0

while temp > 0:
    digit = temp % 10
    sum_digits += digit ** 3
    temp = temp // 10

if sum_digits == num:
    print(num, "is an Armstrong Number")
else:
    print(num, "is Not an Armstrong Number")
    
#4.Count the digit

a=int(input("Enter a number : "))
count=0

while a>0:
    d=a%10
    count+=1
    a=a//10

print("count the digit :",count)

