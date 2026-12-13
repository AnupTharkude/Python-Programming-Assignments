print("Enter your number: ")

A = input()
print(type(A))

#python by default takes input as string, this is why the output of the above code returns 
#the type of variable "A" as string 
#To change the data type of the variable, type casting is used
#Typecasting means to change the data type of the variable as we want

print("Enter your number: ")
A = int(input())
print(type(A))


#when we run this code and it returns the data type as < class 'int'> as we have declared it.