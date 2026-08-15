print("era uma vez um fantasma mal humorado que ")
print("queria invadir um computador mas não tinha motivação ")
print("até que um dia ele viu uma jabuticaba que entrou " )
print("na casa, na hora ele entrou na casa e invadiu")
print("a casa e quando viu o computador do governo la dento")
print("ele o invadiu e bangunçou todas os satelites e sua missão é tira-lo de la")
print("com enigmas respondidos")
nome = input("Indetifique-se, hacker:  ")
print()
print(f'{nome},o fantasma deixou 3 enigmas antes dos satelite se descontrolarem')

print()
print("Enigma 1: Sou o dobro de 21, menos 10.")
resposta1 = int(input('Sua resposta: '))
alvo1 = 2 * 21 - 10
erro1 = resposta1 - alvo1
erro_detectado1 = bool(erro1)

pontuação1 = 1000 - erro1 * erro1
print(f'Pontuação final: {pontuação1} / 1000')
print('====================================================')