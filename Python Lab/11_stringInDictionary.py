# 6(i) Write a program to count the numbers of characters in the string and store them in a dictionary data structure.

text = input("Enter a string: ")

char_count = {}

for ch in text:
    if ch in char_count:
        char_count[ch] += 1
    else:
        char_count[ch] = 1

print(char_count)