#f - strings
#format %

curso = "Python"
"tutoriales de % s"%curso
print("tutoriales de % s"%curso)

nombre = "Alejandro"
edad = 27
"Hola soy, % s y tengo % s años."%(nombre,edad)
print("Hola soy, % s y tengo % s años."%(nombre,edad))

#---------------------
#str.format

nombre = "Alejandro"
edad = 27
print("Que tal soy {} y mi edad es {} años.".format(nombre,edad))

#---------------------
#f-string

nombre = "Alejandro"
edad = 27 
print(f"Hola soy {nombre}, tengo {edad} años.")

#---------------------
# Ejemplo practico

class Estudiante:
    def __init__(self,nombre,apellido,edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad 

    def __str__(self):
        return f" Hola que tal soy {self.nombre} {self.apellido} tengo {self.edad} años. "

nuevo_estudiante = Estudiante("Victor","Arevalo",17)    
print(f"{nuevo_estudiante}")

#---------------------
# Ejemplo practico - 2
# __repr__(self):
# print(f"{objeto_creado !r}")

class Estudiante:
    def __init__(self,nombre,apellido,edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad 

    def __repr__(self):
        return f" Hola que tal soy {self.nombre} {self.apellido} tengo {self.edad} años. "

nuevo_estudiante = Estudiante("Victor","Arevalo",17) 
print(f"{nuevo_estudiante !r}")