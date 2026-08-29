#Ask the user for 5 numbers (using a for loop) and calculate the average.
i = 0
temp = 0
for i in range(0, 5):
    num = int(input("Digite um número: "))
    temp += num
    i = i + 1
avg = temp / 5
print(f"A média dos números digitados é: {avg:.2f}")
print("Fim.")