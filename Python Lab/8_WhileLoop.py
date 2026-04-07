# 4(iii) Write a program using a while loop that asks the user for a number, and prints a countdown from that number to zero.
# Take input from user
num = int(input("Enter a number: "))

# Countdown using while loop
while num >= 0:
    print(num)
    num -= 1