# Secure Login System (Python)

print("===== Welcome to Secure Login System =====")

# Predefined user credentials
stored_username = "Dhananjay"
stored_password = "Python.4"

attempts = 3

while attempts > 0:
    username = input("\nEnter Username: ")
    password = input("Enter Password: ")

    # Check credentials
    if username == stored_username and password == stored_password:
        print("✅ Login Successful!")
        print("Welcome,", username)
        break
    else:
        attempts -= 1
        print("❌ Invalid credentials!")
        print("Attempts left:", attempts)

        if attempts == 0:
            print("🚫 Account Locked due to too many failed attempts.")