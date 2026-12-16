# Programa 2: Programación Orientada a Objetos
# Archivo: mascota.py
# Definición de la clase Mascota

class Mascota:
    # Constructor de la clase
    def __init__(self, nombre, especie, edad):
        # Atributos de la mascota
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar la información
    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

    # Método para simular el sonido de la mascota
    def hacer_sonido(self):
        print(f"{self.nombre} está haciendo un sonido...")
