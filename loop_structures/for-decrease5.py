#Using a negative step, print the numbers from 50 to 0, decreasing by 5.
n = int(input("Digite um número: "))
step = int(input("Digite o passo de decrescimento: "))
for n in range(n, 0, -step):
    print(n)