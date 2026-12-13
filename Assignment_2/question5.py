a=10
b=10
print(id(a)==id(b))

#The output is True since both a and b are assigned 10, they refer to the 
#same integer object, so their id() values are equal so it gives True.

#When you assign a = 10, Python points a to the "10" object in memory.
#When you assign b = 10, Python points b to that exact same object rather than creating
#a duplicate.

