# 6(ii) Write a program to use split and join methods in the string and trace a birthday of a person with a dictionary data structure.

# Using split and join methods
birthday_info = "John, 1990-05-15, USA"

# Split the string to extract details
details = birthday_info.split(", ")

# Create a dictionary to store birthday information
birthday_dict = {
    "Name": details[0],
    "Date of Birth": details[1],
    "Country": details[2]
}

print("Birthday Information Dictionary:", birthday_dict)

# Join the details back into a string
birthday_str = ", ".join(details)
print("Reconstructed Birthday String:", birthday_str)

# birthdays = {
#     "Avika": "12-05-2004",
#     "Rahul": "23-08-2003",
#     "Neha": "15-01-2005"
# }

# name = input("Enter name: ")

# if name in birthdays:
#     bday = birthdays[name]
    
#     # split the date
#     parts = bday.split("-")
    
#     # join with different format
#     new_format = "/".join(parts)
    
#     print(name, "birthday is:", new_format)
# else:
#     print("Name not found")