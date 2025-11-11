a=[1,2]
s= " Python"
def f():
    global a
    global s
    a+=[200]
    s=s+" 3.10"
f()
print(a)
print(s)