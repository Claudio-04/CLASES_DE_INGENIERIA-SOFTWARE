class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def hablar(self):
        return "..."

    def descripcion(self):
        return f"Soy {self.nombre} tengo {self.edad} años."

class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)
        self.raza = raza

    def hablar(self):
        return "Guau guau"

    def descripcion(self):
        return f"Soy {self.nombre} un {self.raza} de {self.edad} años."

    def buscar_pelota(self):
        return f"{self.nombre} está buscando su huesito... Lo encontró!"


class Gato(Animal):
    def __init__(self, nombre, edad):
        super().__init__(nombre, edad)

    def hablar(self):
        return "Miau miau"

    def descripcion(self):
        return f"Soy {self.nombre}, un gato de negro {self.edad} años."

class Pajaro(Animal):
    def __init__(self, nombre, edad, puede_volar=True):
        super().__init__(nombre, edad)
        self.puede_volar = puede_volar

    def hablar(self):
        return "Pío pío"

    def descripcion(self):
        vuela = "puede volar" if self.puede_volar else "no puede volar"
        return f"Soy {self.nombre} un pájaro que {vuela}."

perro1 = Perro("Bobi", 3, "Dalmata")
perro2 = Perro("Kalesy", 5, "Gran Daness")
gato   = Gato("Silvestre", 2)
pajaro = Pajaro("Piolin", 1)

animales = [perro1, perro2, gato, pajaro]

print(" POLIMORFISMO todos hablan ")
for animal in animales:
    print(f"{animal.nombre}: {animal.hablar()}")

print("\n DESCRIPCIONES ")
for animal in animales:
    print(animal.descripcion())

print("\n MÉTODO PROPIO DE PERRO ")
print(perro1.buscar_pelota())

print("\n HERENCIA ")
print(f"¿Bobi es Animal?  {isinstance(perro1, Animal)}")
print(f"¿Bobi es Perro?   {isinstance(perro1, Perro)}")
print(f"¿Rex es Gato?    {isinstance(perro1, Gato)}")