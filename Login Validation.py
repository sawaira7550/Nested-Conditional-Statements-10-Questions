def login_validation(username, password, correct_username, correct_password):
    if username == correct_username:
        if password == correct_password:
            return "Login Successfully!"
        else:
            return "Invalid Password"
    else:
        return "Invalid Username"


username = input("Enter the Username: ")
password = input("Enter the Password: ")
correct_username = input("Enter the Correct Username: ")
correct_password = input("Enter the Correct Password: ")

print(login_validation(username, password, correct_username, correct_password))
