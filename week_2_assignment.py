# Empty List
my_list = []

# Append to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
my_list.append(50)
print("List after appending:", my_list)

# Insert value at index 1
my_list.insert(1, 15)
print("List after inserting 15 at index 1:", my_list)

my_list_2 = [50,60,70]

# Extend my_list with my_list_2
my_list.extend(my_list_2)
print("List after extending with my_list_2:", my_list)

#Remove last element
my_list.pop()
print("List after popping last element:", my_list)

# Sort my_list in ascending order
my_list.sort()
print("List after sorting:", my_list)

#Find and print the index of value 30
index_of_30 = my_list.index(30)
print("Index of 30:", index_of_30)


