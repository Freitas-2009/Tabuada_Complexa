print("---------------------------------------------------------------------------------")
Numero = int(input("Digite um numero para a tabuada: "))
i = int(input("Digite de que numero a tabuada devera começar: "))
Final = int(input("Digite até que numero a tabuada devera ir: "))
print("---------------------------------------------------------------------------------")

while i <= Final:
    print(f" {i} X {Numero} = {i * Numero}")
    i += 1

print("---------------------------------------------------------------------------------")