# 1. Define a tuple (using your example data)
my_tuple = ('p', 'e', 'r', 'm', 'i', 't')
print("Original Tuple:", my_tuple)
print("Type before conversion:", type(my_tuple))

# 2. Convert the tuple to a list using the list() function
my_list = list(my_tuple)

# 3. Display the result
print("\nConverted List:", my_list)
print("Type after conversion:", type(my_list))

# 4. Demonstrating flexibility: Now you can modify it (which you can't do to a tuple)
my_list.append('s')
print("Modified List:", my_list)