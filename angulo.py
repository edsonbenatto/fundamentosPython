import math
a = float(input("cateto oposto: "))
b = float(input("cateto adjacente: "))
angulo = math.atan(a/b)
angulo_graus = math.degrees(angulo)

print(f"O ângulo é: {angulo_graus:.2f}°")


