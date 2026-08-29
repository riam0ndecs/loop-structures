#Create the multiplication table (from 1 to 10) for a number provided by the user.
nuser = int(input("Digite um número para calcular sua tabuada de 1 a 10: "))
i = 1
for i in range(1, 11):
    print(f"{nuser} x {i} = {nuser * i}")