email = input("Enter you email: ").strip()

if "@" in email and " " not in email:
    print("Validated")
else:
    print("Invalid")