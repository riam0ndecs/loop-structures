#Given a number N, count how many times it is possible to divide N by 2, until only the number 1 remains.
N = int(input("Enter a number: "))
n1 = 0
n1 += N
count = 0
while N != 1:
    N //= 2
    count += 1
    print(N)
    if N == 1:
        print("End!")
        break
print(f"How many times it is possible to divide {n1} by 2: {count}")