def square(num):
    return num ** 2
def cube(num):
    return num ** 3
def cube_of_square(num):
    return cube(square(num))
res = cube_of_square(2)
print(res)