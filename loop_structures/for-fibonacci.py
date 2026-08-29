#Print the N elements of the Fibonacci sequence using a for loop.
elem = int(input("Digite o número de elementos desejados da sequência: "))
a, b = 0, 1

print(f"Os primeiros {elem} números da sequência são:")
for c in range(elem):
    print(a, end="")
    a, b = b, a + b
    print()