global_var = "tea"

def print_global_var():
    local_var = 23
    print(global_var)

print_global_var()
print(local_var)