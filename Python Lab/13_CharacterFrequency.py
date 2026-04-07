# Write a program to count frequency of characters in a given file. Can you use character frequency to tell whether the given file is a Python program file, C program file or a text file?

# Input file name
filename = input("Enter file name: ")

# Read file
data = open(filename).read()
freq = {}

for ch in data:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1
print(freq)

python_keywords = ["def", "import", "print", "self", ":"]
c_keywords = ["#include", "printf", "scanf", "int", "void"]

py_count = 0
c_count = 0

for word in python_keywords:
    py_count += data.count(word)

for word in c_keywords:
    c_count += data.count(word)

if py_count > c_count:
    print("Python file")
elif c_count > py_count:
    print("C file")
else:
    print("Text file")