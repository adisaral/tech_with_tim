
def fun_with_exception(x):
    if (x > 5):
        raise Exception(f"{x} is high")
    else:
        return x**x


try:
    sq = fun_with_exception(13)
    print("sq = ", sq)
except Exception as err:
    print("err = ", err)
finally:
    print("everyhing is ok finally")
