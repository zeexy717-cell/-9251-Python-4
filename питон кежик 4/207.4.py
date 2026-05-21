def get_positive_sum(lst):
    """Вычисляет сумму только положительных чисел в списке."""
    total = 0
    
    for el in lst:
        if el > 0:
            total += el
            
    return total