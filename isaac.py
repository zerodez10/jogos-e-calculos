nome = input("Digite seu nome ai vacilão: ")
email = input("Digite seu email ai vacilão: ")

with open("pessoa.txt","a") as beraldo:
    beraldo.write(nome + " |  " + email + "\n")