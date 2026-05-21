def prepare_name(val):
    if isinstance(val, str):
        return val.capitalize()
    return val
def say_hello(name):
    formatted_name = prepare_name(name)
    print(f"Привет, {formatted_name}!")

say_hello('ayur') 
say_hello('AYUR')