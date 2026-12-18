def show(**kwargs):
    print(type(kwargs))
    return kwargs.items()
    
for key, value in show(name="Bhupati", age=23, hobby="singing"):
    print(f"key {key} and the value is {value}")