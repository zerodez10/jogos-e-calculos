def bater_no_juan_com_um_consolo():
    print("bater no juan! bater nele com o consolo ")
def bater_no_juan():
    print("Odeio o juan")
def fazer_pergunta():
    pergunta = input("O juan é gay ? ")
    opçao = int(input("Digite oq deseja fazer: \n 1- bater no juan com um consolo \n 2-bater no juan"))
    if opçao == 1:
        bater_no_juan_com_um_consolo()
    else:
        bater_no_juan()

fazer_pergunta()