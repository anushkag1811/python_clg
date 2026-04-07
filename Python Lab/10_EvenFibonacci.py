# 5(ii) By considering the terms in the Fibonacci sequence whose values do not exceed four million, WAP to find the sum of the even-valued terms.

a = 1
b = 2
sum = 0

while a <= 4000000:
    if a % 2 == 0:
        sum = sum + a
    
    a,b = b,a+b
    
print("Sum of the even-valued terms in the Fibonacci sequence : ", sum)