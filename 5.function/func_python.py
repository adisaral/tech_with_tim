def multiplt_num(x, y):
    print("inside function with x,y,z", x, y)
    return x*y, x+y


r1, r2 = multiplt_num(2, 3)
print("r1,r2 = ", r1, r2)  # return tuple


# functions are object
def fun1(x):
    def fun2():
        print(x)
    return fun2


fun1(2)()


# * args , **kwargs
def func_args(*args, **kwargs):
    pass


# // unpack operator in python
x = [10, 20, 30, 40, 50, 60]
print(*x)  # 10 20 30 40 50 60


# scope and global
x = "tim"


def func_scope_test(name):
    # global x : never use that
    x = name


print(x)
func_scope_test("chnaged")
print(x)
