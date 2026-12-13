a = 10
b = 10

print(id(a))
print(id(b))

a = [10]
b = [10]

print(id(a))
print(id(b))


# In output , as the value stored in first two variables are integers they have the exact same id.
# but as next two values stored in next two variables are list so they have different id. (first half the numbers are same)

  #  Output :
  #  140731468981448
  #  140731468981448
  #  1840038437248
  #  1840038584896  




