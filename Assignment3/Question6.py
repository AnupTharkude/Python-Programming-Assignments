import sys
value = input("Enter a value:")
print("Data Type:",type(value))
print("Memory address:",id(value))
print("Siza in Bytes:",sys.getsizeof(value))