import random
import tkinter as tk
from tkinter import messagebox

Lista_de_palabras = {
    "Principiante": ["SOL", "CASA", "GATO", "TECLADO", "PYTHON"],
    "Intermedio": ["PYTHON", "COMPUTADORA", "TECLADO", "INTERNET"],
    "Experto": ["COMPUTADORA", "PROGRAMACION", "TECNOLOGIA", "DESARROLLO"],
}

Intentos_por_nivel = {
    "Principiante": 6,
    "Intermedio": 5,
    "Experto": 4,
}

def obtener_palabra(nivel="Intermedio"):
    palabra = random.choice(Lista_de_palabras[nivel])
    return palabra.upper()


def visualizar_ahorcado(intentos, max_intentos=6):
    dibujos = [
        """
         -----
         |   |
         O   |
        /|\\  |
        / \\  |
        =========
        """,
        """
         -----
         |   |
         O   |
        /|\\  |
        /    |
        =========
        """,
        """
         -----
         |   |
         O   |
        /|\\  |
             |
        =========
        """,
        """
         -----
         |   |
         O   |
        /|   |
             |
        =========
        """,
        """
         -----
         |   |
         O   |
         |   |
             |
        =========
        """,
        """
         -----
         |   |
         O   |
             |
             |
        =========
        """,
        """
         -----
         |   |
             |
             |
             |
        =========
        """,
    ]

    if intentos > 6:
        return dibujos[-1]

    indice = max(0, min(len(dibujos) - 1, intentos))
    return dibujos[indice]


def juego(root, nivel_inicial="Intermedio"):
    nivel_actual = nivel_inicial
    palabra = obtener_palabra(nivel_actual)
    palabra_completa = "_" * len(palabra)
    estado_adivinado = False
    letras_adivinadas = []
    palabras_adivinadas = []
    intentos = Intentos_por_nivel[nivel_actual]

    def actualizar_pantalla(mensaje=""):
        dibujo_label.config(text=visualizar_ahorcado(intentos, Intentos_por_nivel[nivel_actual]))
        palabra_label.config(text=" ".join(palabra_completa))
        estado_label.config(
            text=f"Nivel: {nivel_actual}  |  Intentos restantes: {intentos}"
        )
        usadas = letras_adivinadas + palabras_adivinadas
        usadas_label.config(
            text="Intentos hechos: " + (", ".join(usadas) if usadas else "Ninguno")
        )
        if mensaje:
            mensaje_label.config(text=mensaje)

    def reiniciar(nuevo_nivel=None):
        nonlocal nivel_actual, palabra, palabra_completa, estado_adivinado
        nonlocal letras_adivinadas, palabras_adivinadas, intentos

        if nuevo_nivel is not None:
            nivel_actual = nuevo_nivel

        palabra = obtener_palabra(nivel_actual)
        palabra_completa = "_" * len(palabra)
        estado_adivinado = False
        letras_adivinadas = []
        palabras_adivinadas = []
        intentos = Intentos_por_nivel[nivel_actual]

        entrada.config(state="normal")
        boton_comprobar.config(state="normal")
        entrada.delete(0, tk.END)
        actualizar_pantalla("¡Nuevo juego! Escribe una letra o la palabra completa.")
        entrada.focus_set()

    def procesar_entrada(_evento=None):
        nonlocal palabra_completa, estado_adivinado, intentos

        if estado_adivinado or intentos <= 0:
            return

        entrada_texto = entrada.get().strip().upper()
        entrada.delete(0, tk.END)

        if len(entrada_texto) == 1 and entrada_texto.isalpha():
            if entrada_texto in letras_adivinadas:
                actualizar_pantalla(f"Has adivinado la letra {entrada_texto}")
            elif entrada_texto not in palabra:
                actualizar_pantalla(f"{entrada_texto} no está en la palabra.")
                intentos -= 1
                letras_adivinadas.append(entrada_texto)
            else:
                actualizar_pantalla(f"¡Bien hecho! {entrada_texto} está en la palabra.")
                letras_adivinadas.append(entrada_texto)
                palabra_lista = list(palabra_completa)
                indices = [i for i, letra in enumerate(palabra) if letra == entrada_texto]
                for index in indices:
                    palabra_lista[index] = entrada_texto
                palabra_completa = "".join(palabra_lista)
                if "_" not in palabra_completa:
                    estado_adivinado = True

        elif len(entrada_texto) == len(palabra) and entrada_texto.isalpha():
            if entrada_texto in palabras_adivinadas:
                actualizar_pantalla(f"Ya intentaste la palabra {entrada_texto}")
            elif entrada_texto != palabra:
                actualizar_pantalla(f"{entrada_texto} no es la palabra.")
                intentos -= 1
                palabras_adivinadas.append(entrada_texto)
            else:
                estado_adivinado = True
                palabra_completa = palabra
                actualizar_pantalla("¡Adivinaste la palabra completa!")
        else:
            actualizar_pantalla("Intento inválido.")

        actualizar_pantalla()

        if estado_adivinado:
            entrada.config(state="disabled")
            boton_comprobar.config(state="disabled")
            messagebox.showinfo("¡Felicidades!", "¡Felicidades! ¡Has adivinado la palabra!")
        elif intentos <= 0:
            palabra_completa = palabra
            actualizar_pantalla()
            entrada.config(state="disabled")
            boton_comprobar.config(state="disabled")
            messagebox.showinfo(
                "Sin intentos",
                f"¡Lo siento! Te has quedado sin intentos. La palabra era {palabra}.",
            )

    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(
        root,
        text="¡Bienvenido al juego del Ahorcado!",
        font=("Arial", 20, "bold"),
        bg="#FAF3E8",
        fg="#2B7A9B",
    ).pack(pady=10)

    # Selector de niveles
    frame_niveles = tk.Frame(root, bg="#FAF3E8")
    frame_niveles.pack(pady=4)
    tk.Label(
        frame_niveles,
        text="Dificultad:",
        font=("Arial", 11, "bold"),
        bg="#FAF3E8",
        fg="#0077B6",
    ).pack(side="left", padx=5)
    for nivel in Intentos_por_nivel:
        tk.Button(
            frame_niveles,
            text=f"{nivel} ({Intentos_por_nivel[nivel]})",
            font=("Arial", 10, "bold"),
            bg="#A8DADC",
            fg="#1D3557",
            command=lambda n=nivel: reiniciar(n),
        ).pack(side="left", padx=4)

    estado_label = tk.Label(
        root,
        text="",
        font=("Arial", 12, "bold"),
        bg="#FAF3E8",
        fg="#2A6F97",
    )
    estado_label.pack(pady=4)

    dibujo_label = tk.Label(
        root,
        text="",
        font=("Courier", 12),
        justify="left",
        bg="#FFFDF9",
        fg="#2A6F97",
        relief="solid",
        bd=1,
        padx=15,
        pady=8,
    )
    dibujo_label.pack(pady=6)

    palabra_label = tk.Label(
        root,
        text="",
        font=("Arial", 22, "bold"),
        bg="#FAF3E8",
        fg="#2B7A9B",
    )
    palabra_label.pack(pady=6)

    usadas_label = tk.Label(
        root,
        text="",
        font=("Arial", 10),
        bg="#FAF3E8",
        fg="#48CAE4",
    )
    usadas_label.pack()

    mensaje_label = tk.Label(
        root,
        text="",
        font=("Arial", 11, "bold"),
        bg="#FAF3E8",
        fg="#0096C7",
    )
    mensaje_label.pack(pady=5)

    entrada = tk.Entry(
        root,
        font=("Arial", 15),
        width=16,
        justify="center",
        fg="#2A6F97",
    )
    entrada.pack(pady=4)
    entrada.bind("<Return>", procesar_entrada)
    entrada.focus_set()

    frame_acciones = tk.Frame(root, bg="#FAF3E8")
    frame_acciones.pack(pady=8)

    boton_comprobar = tk.Button(
        frame_acciones,
        text="Comprobar",
        font=("Arial", 11, "bold"),
        bg="#E63946",
        fg="white",
        command=procesar_entrada,
    )
    boton_comprobar.pack(side="left", padx=6)

    tk.Button(
        frame_acciones,
        text="Jugar de nuevo",
        font=("Arial", 11),
        bg="#E9ECEF",
        fg="#2A6F97",
        command=lambda: reiniciar(),
    ).pack(side="left", padx=6)

    actualizar_pantalla("Escribe una letra o la palabra completa.")


def main():
    ventana = tk.Tk()
    ventana.title("Juego del Ahorcado")
    ventana.geometry("620x620")
    ventana.config(bg="#FAF3E8")

    juego(ventana, "Intermedio")
    ventana.mainloop()


if __name__ == "__main__":
    main()