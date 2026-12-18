# 15.5 [Hard] Explain the LEGB rule with a small program that shows
# all four scopes: Local, Enclosing, Global, Built-in.
#
# LEGB = the order Python searches for a name:
#   L -> Local      (inside the current function)
#   E -> Enclosing  (inside an outer function, for nested functions)
#   G -> Global     (module level)
#   B -> Built-in   (names Python preloads, e.g. len, print)

x = "global"                     # G: Global scope


def outer():
    y = "enclosing"              # E: Enclosing scope

    def inner():
        z = "local"              # L: Local scope

        print("Local    :", z)   # found in L
        print("Enclosing:", y)   # not in L -> found in E
        print("Global   :", x)   # not in L or E -> found in G
        print("Built-in :", len([1, 2]))   # not in L/E/G -> found in B

    inner()


outer()
