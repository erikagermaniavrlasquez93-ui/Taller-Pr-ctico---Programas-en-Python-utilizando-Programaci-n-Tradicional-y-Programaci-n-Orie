# Programa 1: Programación Tradicional
# Sistema para registrar y mostrar información de una mascota
# No se utilizan clases ni objetos

# Función para registrar los datos de la mascota
def registrar_mascota():
    print("=== REGISTRO DE MASCOTA ===")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))
    return nombre, especie, edad

# Función para mostrar la información registrada
def mostrar_informacion(nombre, especie, edad):
    print("\n=== INFORMACIÓN DE LA MASCOTA ===")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")

# Ejecución principal del programa
if __name__ == "__main__":
    # Llamamos a la función para registrar
    nom, esp, ed = registrar_mascota()
    # Llamamos a la función para mostrar
    mostrar_informacion(nom, esp, ed)
