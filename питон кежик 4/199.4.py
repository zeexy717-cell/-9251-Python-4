def sum_squares(lst):
    total = 0
    for num in lst:
        total += num ** 2
    return total

nums = [1, 2, 3] 
print(sum_squares(nums))