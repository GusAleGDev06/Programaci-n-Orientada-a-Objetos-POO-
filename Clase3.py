#If - Elif - Else
#Si solo hay dos posibles variables, se usa If - Else / Si se tienen más posibles variables, se usa If - Elif - Else (Las veces que se necesite Elif y se termina con Else)

Edad = 18

if Edad >= 18:
    print("Es mayor de edad")
else:
    print("Es menor de edad")

#-------------------  
# If - Elif - Else  

Edad = 12 

if Edad <= 18:
    print("Es joven")
elif Edad >= 60: 
    print("Es viejo")
else:
    print("Es viejo")

#-------------------
# Bucles - For

frutas = ["manzana", "banana", "naranja"]

for fruta in frutas:
    print(fruta)
    print("Cepeda presidente!")

#-------------------
# Bucles - While

contador = 0

while contador < 3: #True
    print(contador) #En este caso, desplegara "contador" de manera infinita - Por lo cual se agrega segunda linea para detener iteracion infinita
    contador += 1 #Este parametro corrije la iteracion infinita

#-----------------------
#Metodo Constructor 
# __init__()

class Persona:
    pass
    def __init__(self,nombre,año):
        self.nombre = nombre
        self.año = año 
    def descripcion(self):
        return " {} tiene {} años ".format(self.nombre,self.año)
    def comentario(self, frase):
        return " {} dice: {} ".format(self.nombre,frase)
    
doctor = Persona("Alberto",30)  
 
print(doctor.nombre)
print(doctor.descripcion()) 
print(doctor.comentario("Hola que tal"))

#-----------------------
#Modificar un atributo

class Email:
    def __init__(self):
        self.enviado = False
    def enviar_correo(self):
        self.enviado = True

mi_correo = Email()

print(mi_correo.enviado)
mi_correo.enviar_correo()
print(mi_correo.enviado)    