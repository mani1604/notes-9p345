def add(*nums):
    print(sum(nums))


add(10, 20) # 30
add(1, 5, 3) # 9
add(1, 0, -1, 8) # 8
add(10, 20, 30, 40, 50) # 150


def f1(**kwargs):
    print(kwargs)
    v = kwargs.values()
    print(sum(v))

f1(x=1, y=2)

