dict = {"key1": 1, "key2": 4, "key3": 3, 4: "value4"}
dict[5] = "five"
print("dict = ", dict)
del dict[5]
print("dict = ", dict)
for key_tmp, value_tmp in dict.items():
    print(key_tmp, value_tmp)
