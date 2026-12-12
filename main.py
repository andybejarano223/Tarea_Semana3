from mascota import Mascota

def registrar_mascota():
    print("\n--- REGISTRO DE MASCOTA ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    
    while True:
        try:
            edad = int(input("Ingrese la edad (años): "))
            break
        except ValueError:
            print("Por favor, ingrese un número válido para la edad.")
    
    return Mascota(nombre, especie, edad)

if _name_ == "_main_":
    print("===== SISTEMA DE GESTIÓN DE MASCOTAS =====")
    print("    Programación Orientada a Objetos")
    
    mascota1 = registrar_mascota()
    print("\n--- REGISTRO DE SEGUNDA MASCOTA ---")
    mascota2 = registrar_mascota()
    
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
    
    print("\nPrograma finalizado con éxito.")