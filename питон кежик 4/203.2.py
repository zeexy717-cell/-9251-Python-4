def func(lst):
    sum_val = 0
    for el in lst:
        sum_val += el
    return sum_val

tst = [1, 3, 6]

res = func(tst)

print(res)