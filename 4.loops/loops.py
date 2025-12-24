# for
print("*"*20, "For Loops - basic syantax", "*"*20)
for i in range(1, 10, 1):  # start, stop(exclusive), step
    print("Iteration:", i)

for i in ["one", 2, 3, 4]:
    print("Iteration:", i)

print("*"*20, "For Loop - enumurate array", "*"*20)
x = ["apple", "banana", "cherry"]
for i, item in enumerate(x):  # start, stop(exclusive), step
    print("Iteration:", i)
    print("Item:", item)

# while
print("*"*20, "while", "*"*20)

count = 1
while True:
    print("inside while", count)
    count += 1
    if count > 5:
        break
print("outside while")
