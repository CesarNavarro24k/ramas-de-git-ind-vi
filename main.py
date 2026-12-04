import random 
import time 


numero = random.randint(1,5)

while True:
    adivina = int(input("Cual crees que es el numero entre 1 y 5:"))
    if adivina == numero:
        print("Has adivinado el numero!")
        break
    elif adivina < numero:
        print("El numero que debes adivinar es mayor")
    elif adivina > numero:
        print("El numero que debes adivinar es menor")
    else:
        print("No lo has adivinado, el numero era", numero)