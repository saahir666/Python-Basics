age = int (input("Enter you age: "))
access = True if age >= 18 else False 
print("Access granted" if access else "Access denied")
print("Login successful", access)