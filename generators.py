#generators
#a=[expr for var in collection/range]
'''a=[i for i in range(16)]
print(a)
print(type(a))'''

a=(i for i in range(16))
print(*a)
print(type(a))

#print(list(a))
#print(tuple(a))
#print(set(a))


#yield

'''a,b=[int(x) for x in input("enter the valurs")
     .split(",")]
def data(a,b):
    while a<b:
        #yield a
        a=a+1
        yield a
print(*data (a,b))'''


#yield v/s retrun
'''def mygen():
    #return "python"
    #return "java"
    #return "c"
    return "python","java","c"
print(*mygen())'''

'''def mygen():
    yield "vja"
    yield "hyd"
    yield "vzg"
print(*mygen())

#next()
d=(mygen())
print(next(d)
print(next(d)
print(next(d)'''
