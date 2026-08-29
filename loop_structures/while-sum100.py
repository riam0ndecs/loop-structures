#Ask the user for numbers and keep adding them up as long as the sum does not exceed 100. At the end, display how many numbers were entered.
total = 0
ent_num = 0
while total <= 99:
    sum = int(input("Enter a number: "))
    total += sum
    ent_num += 1
    print("The sum is: ", total)
print("You reached the maximum value!")
print(f"entered numbers: {ent_num}")