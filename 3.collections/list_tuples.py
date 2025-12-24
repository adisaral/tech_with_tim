# collection - ordered or unorderd group of items
# 1.list - ordered, mutable, allows duplicate elements
# 2.tuple - ordered, immutable, allows duplicate elements


print("*"*20, "List Tuple Intro", "*"*20)
list = [10, 20, 30, 40, 50, "true", 10.5, True]
print("List:", list)
print("Type of list:", type(list))
tuple = (10, 20, 30, 40, 50, "true", 10.5, True)
print("Tuple:", tuple)
print("Type of tuple:", type(tuple))
# accessing elements
print("First element of list:", list[0])
print("Second element of tuple:", tuple[1])
# modifying list
list[0] = 15
list.append(60)
list.extend([70, 80])
list.remove(20)
print("Modified List:", list)
pop_item = list.pop()  # removes and returns last item
print("Popped item from list:", pop_item)
# tuple[0] = 15  # This will raise TypeError as tuples are immutable


# list are refrence types
print("*"*20, "List Refrence Types", "*"*20)
list1 = [1, 2, 3]
list2 = list1  # both list1 and list2 refer to the same list object
list2.append(4)
print("list1 after modifying list2:", list1)  # Output: [1,


# slice operator
print("*"*20, "slice operator", "*"*20)
list_11 = ["one", "two", "three", "four"]
print("slice for reversing list", list_11[3:-1:-1])
str_11 = "HelloWorld"
print("slice for reversing string", str_11[::-1])
