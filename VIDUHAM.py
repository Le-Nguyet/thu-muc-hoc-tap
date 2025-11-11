
s="Python"
def f():
    s="Java"
    def f1():
        print(s)
        def f11():
            print(s)
            return
        f11()
        return
    f1()
    return
f()
print(s)