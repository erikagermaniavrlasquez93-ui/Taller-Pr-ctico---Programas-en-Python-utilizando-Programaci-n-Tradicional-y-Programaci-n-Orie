# Programa 2: Programación Orientada a Objetos
# Archivo: main.py
# Creación de objetos y ejecución de métodos

# Importamos la clase Mascota desde el archivo mascota.py
from mascota import Mascota

if __name__ == "__main__":
    print("=== SISTEMA DE GESTIÓN DE MASCOTAS (POO) ===")

    # Creamos el primer objeto de la clase Mascota
    mascota1 = Mascota("Luna", "Perro", 3)
    # Creamos el segundo objeto de la clase Mascota
    mascota2 = Mascota("Milo", "Gato", 2)

    print("\n--- Mascota 1 ---")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    print("\n--- Mascota 2 ---")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
