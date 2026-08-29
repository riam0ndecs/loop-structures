#Given an interval [A, B] provided by the user, print separately which numbers are even and which are odd.
a = int(input("Digite um numero inteiro: "))
b = int(input("Digite outro numero inteiro: "))
for i in range(a, b + 1):
    if i % 2 == 0:
        print(f"{i} é par")
    elif i % 2 != 0:
        print(f"{i} é ímpar")