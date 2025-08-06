lista = ["maçã", "banana", "laranja"]

def atualizar_lista():
  antigo = input("item que deseja substituir: ")
  if antigo in lista:
    novo = input("Novo item: ")
    index = lista.index(antigo)
    lista[index] = novo
    print("lista atualizada:", lista)
  else:
    print(f"{antigo} não está na lista.")