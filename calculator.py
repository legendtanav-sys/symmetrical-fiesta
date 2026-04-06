def Add(P, Q):
    # this function is used to add 2 numbers
    return P + Q
def subtract(P, Q):
    # this function is used to subtract 2 numbers
    return P - Q
def Multiply(P, Q):
    # this function is used to multiply 2 numbers
    return P * Q
def divide(P, Q):
    # this function is used to divide 2 numbers
    return P / Q

# we will take the inputs from the user
print("please select the information")
print("1. Add")
print("2. subtract")
print("3. Multiply")
print("4. divide")
choice = input("Enter choice(1/2/3/4):")

num_1 = float(input("enter first number: "))
num_2 = float(input("enter second number: "))

if choice == '1':
    print(num_1, "+", num_2, "=", Add(num_1, num_2))
elif choice == '2':
    print(num_1, "-", num_2, "=", subtract(num_1, num_2))

elif choice == '3':
    print(num_1, "*", num_2, "=", Multiply(num_1, num_2))
elif choice == '4':
    print(num_1, "/", num_2, "=", divide(num_1, num_2))
else:
    print("its an invalid request")