def total(*args):
    print(type(args))
    return sum(args)

print(total(34,23,1,323,3))