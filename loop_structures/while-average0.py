#Ask the user for numbers until they enter 0, and calculate the average of the numbers entered (excluding the 0).
totalnum = 0
sum = 0
number = float(input("Enter a number (0 to stop): "))

while number != 0:
    sum += number
    totalnum += 1
    number = float(input("Enter a number (0 to stop): "))


if totalnum > 0:
    average = sum / totalnum
    print("The average is: ", average)
else:
    print("No numbers were entered.")