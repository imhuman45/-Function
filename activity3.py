def add(x,y):
    return x+y
def subtract(x,y):
    return x-y
def multiply(x,y):
    return x * y
def divide(x,y):
    return x / y
num_1 = int(input("Please enter the first number: "))
num_2 = int(input("please ennter the second number: "))

print("please select operation.")
print("a. Add")
print("b. Subtract")
print("c. Multiply")
print("d. Divide")

choice = input("please enter choice (a/b/c/d): ")

if choice == 'a':
    print(num_1, "+" , num_2, "=", add(num_1, num_2))
elif choice == 'b':
    print(num_1, "-" , num_2, "=", subtract(num_1, num_2))
elif choice == 'c':
    print(num_1, "*" , num_2, "=", multiply(num_1, num_2))
elif choice ==  'd':
    print(num_1, "/",num_2, "=", divide(num_1, num_2))
else:
    print("")