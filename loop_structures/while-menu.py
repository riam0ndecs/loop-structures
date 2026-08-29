#Create a menu (1-Add, 2-Subtract, 0-Exit) that keeps displaying until the user chooses to exit.
print("Welcome to the menu!")
print("Choose an option:\n 1-Add\n 2-Subtract\n 0-Exit")
opt = int(input("Choose an option: "))
num1 = 0
first_num = True

while opt != 0:
    if opt == 1:
        num = int(input("Enter a number: "))
        if first_num:
            num1 = num
            first_num = False
        else:
            num1 += num

    elif opt == 2:
        num = int(input("Enter a number: "))
        if first_num:
            num1 = num
            first_num = False
        else:
            num1 -= num

    print("Choose an option:\n 1-Add\n 2-Subtract\n 0-Exit")
    opt = int(input("Choose an option: "))
print(f"The total is: {num1}")