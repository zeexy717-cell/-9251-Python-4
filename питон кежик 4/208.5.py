def convert_num_to_str(val):
    if isinstance(val, (int, float)):
        return str(val)
    return val

print(repr(convert_num_to_str(123)))  
print(repr(convert_num_to_str(12.5)))   
print(repr(convert_num_to_str('abc'))) 