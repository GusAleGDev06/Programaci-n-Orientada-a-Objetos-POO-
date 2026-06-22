#Polimorfismo - Es la capacidad que tienen los objetos en diferentes clases para usar un comportamiento o atributo del mismo nombre pero con diferente valor
#Sobre cargda de métodos

class Auto:
    rueda = 4
    def desplazamiento(slef):
        print("El auto se esta desplazando sobre 4 ruedas")

class Moto:
    rueda = 2
    def desplazamiento(self):
        print("La moto se esta desplazando sobre 2 ruedas")   

#---------------------
#Polimosfirmo con Funcion

class Tomate:
    def tipo(self):
        print("vegetal")

    def color(self):
        print("rojo")    

class Manzana: 
    def tipo(self):
        print("fruta")

    def color(self):
        print("verde")     

#def dentro de una clase es un metodo, fuera de ella es una Funcion

def funcion(objeto):
    objeto.tipo()
    objeto.color()

nuevo_tomate = Tomate()
funcion(nuevo_tomate)

nueva_manzana = Manzana()
funcion(nueva_manzana)


#---------------------
#Polimosfirmo con Método

class Colombia: 
    def capital(self):
        print("Bogota")

    def idioma(self):
        print("español")    

class Francia: 
    def capital(self):
        print("Paris")

    def idioma(self):
        print("frances")  

colombiano = Colombia()
frances = Francia()   

#Para que funcione la iteración se debe tener minimo dos objetos

for pais in (colombiano,frances):
    pais.capital()
    pais.idioma()    

#---------------------
#Polimorfismo con Herencia 

class Animales:
    def __init__(self,nombre):
        self.nombre= nombre
        
    def tipo_animal(self):
        pass

class Leon(Animales):
    def tipo_animal(self):
        print("animal salvaje")

class Perro(Animales):
    def tipo_animal(self):
        print("animal domestico")

nuevo_animal = Leon("Simba")
nuevo_animal.tipo_animal()   

nuevo_animal2 = Perro("Killer") 
nuevo_animal2.tipo_animal() 

#---------------------

class Aves: 
    def volar(self):
        print("La mayoria de las aves pueden volar, pero algunas no")

class Aguila(Aves):
    def volar(self):
        print("Las aguilas pueden volar")

class Gallina(Aves):
    def volar(self):
        print("La gallina no puede volar")

obj_ave = Aves()
obj_ave.volar()

obj_gallina = Gallina()
obj_gallina.volar()

obj_aguila = Aguila()
obj_aguila.volar()
