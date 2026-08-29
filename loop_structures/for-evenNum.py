#Sum all the even numbers between 0 and n(n given by user).
n = int(input("Enter a number: "))
for i in range(0, n+1):
    if i % 2 == 0:
        print(i)
        i += 1
