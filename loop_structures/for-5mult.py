#Sum all the multiples of 5 between 0 and N.
n = int(input("Enter a number: "))
for c in range(0, n+1):
    if c % 5 == 0:
        print(c)