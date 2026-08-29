#Simulate a password system with a maximum of 3 attempts; if all three are incorrect, display "account locked".
att = 1
passwd = 12345
while att <= 3:
    login = int(input("Welcome! Enter your password: "))
    if login == passwd:
        print("You are logged in!")
        break
    else:
        print("Password incorrect! Try again!")
        att += 1
if att > 3:
    print("Account Locked!")