name=" Python"
def foo():
    name = "Java"
    print(name)
    def bar():
        nonlocal name
        name = ' C++'
        print(name)
    bar()
    print(name)
foo()
print(name)