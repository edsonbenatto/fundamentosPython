# GERA 6 NUMEROS ALEATÓRIOS ENTRE 1 E 60

import random

import math
math.




def gerar_numeros():
    numeros = []
    while len(numeros) < 6:
        numero = random.randint(1, 60)
        if numero not in numeros:
            numeros.append(numero)
    return sorted(numeros)  

if __name__ == "__main__":
    numeros_gerados = gerar_numeros()
    print("Números gerados para a Mega Sena:", numeros_gerados)