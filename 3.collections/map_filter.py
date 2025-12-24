

list_tmp = [2, 4, 5, 6, 7]

# map
mp = map(lambda x: x+2, list_tmp)
print("mp", list(mp))


# filter
fl = filter(lambda x: x % 2 == 0, list_tmp)
print("mp", list(fl))
