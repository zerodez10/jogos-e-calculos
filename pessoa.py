nome = input(f"Digite seu nomne: ")
nota1 = int(input(f"Digite sua primeira nota1: "))
nota2 = int(input(f"Digite sua segunda nota2: "))
nota3 = int(input(f"Digite sua terceira nota3: "))
try:
    media = (nota1 + nota2 + nota3) / 3
    with open("pessoa.txt" , "a") as arquivo:
        arquivo.write(nome + " | " + " str (nota1) + " | " + " (nota2) + " | " + " (nota3) " + " | "+ "{media:.2f} \n")
except:
    print("Digite as notas corretamente! ")
    