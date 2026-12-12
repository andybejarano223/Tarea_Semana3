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
    
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }
    return mascota


def mostrar_informacion(mascota):
    print("\n" + "=" * 40)
    print("      INFORMACIÓN DE LA MASCOTA")
    print("=" * 40)
    print(f" Nombre:  {mascota['nombre']}")
    print(f" Especie: {mascota['especie']}")
    print(f" Edad:    {mascota['edad']} años")
    print("=" * 40)


if _name_ == "_main_":
    print("===== SISTEMA DE GESTIÓN DE MASCOTAS =====")
    print("       Programación Tradicional")
    
    datos_mascota = registrar_mascota()
    mostrar_informacion(datos_mascota)
    
    print("\nPrograma finalizado con éxito.")