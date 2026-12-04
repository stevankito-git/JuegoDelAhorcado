import random

Lista_de_palabras = ["python", "computadora", "programacion", "teclado", "internet"]

def obtener_palabra():
    palabra = random.choice(Lista_de_palabras)
    return palabra.upper()

def juego(palabra):
    palabra_completa = "_" * len(palabra)
    estado_adivinado= False
    letras_adivinadas = []
    palabras_adivinadas = []
    intentos = 6

    print("¡Bienvenido al juego del Ahorcado!")
    print(palabra_completa)
    print("\n")
    
    while not estado_adivinado and intentos > 0:
        entrada= input("Por favor , escribe una letra o la palabra completa: ").upper()
        if len(entrada) == 1 and entrada.isalpha():
            if entrada in letras_adivinadas:
                print("Has adivinado la letra", entrada)
            elif entrada not in palabra:
                print(entrada, "no está en la palabra.")
                intentos -= 1
                letras_adivinadas.append(entrada)
            else:
                print("¡Bien hecho!", entrada, "está en la palabra.")
                letras_adivinadas.append(entrada)
                palabra_lista = list(palabra_completa)
                indices = [i for i, letra in enumerate(palabra) if letra == entrada]
                for index in indices:
                    palabra_lista[index] = entrada
                palabra_completa = "".join(palabra_lista)
                if "_" not in palabra_completa:
                    estado_adivinado = True
        elif len(entrada) == len(palabra) and entrada.isalpha():
            if entrada in letras_adivinadas:
                print("Has adivinado la letra", entrada)
            elif entrada != palabra:
                print(entrada, "no está en la palabra.")
                intentos -= 1
                letras_adivinadas.append(entrada)
            else:
                estado_adivinado = True
                palabra_completa = palabra
        else:
            print("Intento inválido.")
        print(palabra_completa)
        print("\n")

    if estado_adivinado:
        print("¡Felicidades! ¡Has adivinado la palabra!")

    else:
        print("¡Lo siento! Te has quedado sin intentos. La palabra era " + palabra + ".")
              
def main():
    palabra = obtener_palabra()
    juego(palabra)    
    while input("¿Quieres jugar de nuevo? (S/N) ").upper() == "S":
        palabra = obtener_palabra()
        juego(palabra)

if __name__ == "__main__":
    main()