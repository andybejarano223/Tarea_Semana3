class Mascota:
    def _init_(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
    
    def mostrar_informacion(self):
        print("\n" + "=" * 40)
        print("      INFORMACIÓN DE LA MASCOTA")
        print("=" * 40)
        print(f" Nombre:  {self.nombre}")
        print(f" Especie: {self.especie}")
        print(f" Edad:    {self.edad} años")
        print("=" * 40)
    
    def hacer_sonido(self):
        print(f"{self.nombre} hace: ¡Guau guau! / ¡Miau!")