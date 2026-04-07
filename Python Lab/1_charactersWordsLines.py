# 8 (ii) Write a program to compute the number of characters, words and lines in a file.
f = open("sample.txt")

text = f.read()

print("Characters:", len(text))
print("Words:", len(text.split()))
print("Lines:", len(text.splitlines()))

f.close()