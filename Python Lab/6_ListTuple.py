# 4(i). Write a Program to demonstrate list and tuple in python.

# Demonstrating List
my_list = [10, 20, 30, 40]
print("List:", my_list)

# List is mutable (can be changed)
my_list.append(50)
print("After adding element:", my_list)

my_list[1] = 25
print("After modifying element:", my_list)


# Demonstrating Tuple
my_tuple = (1, 2, 3, 4)

print("\nTuple:", my_tuple)

# Tuple is immutable (cannot be changed)
# my_tuple[1] = 10   # This will give an error

print("Access element from tuple:", my_tuple[2])