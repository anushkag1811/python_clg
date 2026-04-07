# Write a program to print each line of a file in reverse order.

f = open("a.txt", "r")

for line in f:
    print(line.strip()[::-1])

f.close()