#Metodos 
#Class + Nombre de clase: DEF + Nombre de metodo (SELF): SELF.Nombre de la variable = Algoritmo 

class Matematica:
    def suma(self):
        self.n1 = 2
        self.n2 = 3

s = Matematica()
s.suma()

print(s.n1 + s.n2)

#----------------------
#Metodos - Constructor __init__(self):

class Ropa: 
    def __init__(self):
        self.marca = "Gucci"
        self.talla = "M"
        self.color = "Rojo"

camisa = Ropa()
print(camisa.talla)   
print(camisa.marca)    

#----------------------
#Metodos - Calculadora

class Calculadora: 
    def __init__(self,n1,n2):
        self.suma = n1 + n2
        self.resta = n1 - n2
        self.producto = n1 * n2
        self.division = n1 / n2

operacion = Calculadora(5,6)
print(operacion.division)   

#----------------------
#Funciones para atributos - hasattr

class Persona:
    edad = 27
    nombre = "Carlos"

doctor = Persona()
print("El doctor tiene una edad?", hasattr(doctor,"edad"))

#----------------------
#Funciones para atributos - setattr

class Persona:
    edad = 27
    nombre = "Carlos"

doctor = Persona()
print("antes: ", doctor.nombre)
setattr(doctor, "nombre", "Alejandro")
print("ahora se llama:", doctor.nombre)  

#----------------------
#Funciones para atributos - delattr

class Persona:
    edad = 27
    nombre = "Carlos"
    pais = "Brazil"

doctor = Persona()
delattr(Persona, "pais")
