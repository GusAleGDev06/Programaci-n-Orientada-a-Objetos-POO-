#Herencias
#Tipo Padre - Hijo

class Pokemon:
    pass
    def __init__(self,nombre,tipo):
        self.nombre = nombre 
        self.tipo = tipo
    def descripcion(self):
        return " {} Es un Pokemon de tipo: {} ".format(self.nombre,self.tipo)

class Pikachu(Pokemon):
    def ataque(self,tipoataque):
        return " {} tipo de ataque: {} ".format(self.nombre, tipoataque)

class Charmander(Pokemon):
    def ataque(self,tipoataque):
        return " {} tipo de ataque: {} ".format(self.nombre, tipoataque)   

nuevo_pokemon = Pikachu("Goodies", "electrico")
print(nuevo_pokemon.descripcion())
print(nuevo_pokemon.ataque("impacto trueno")) 


#---------------------
#Calculadora
#Herencia - Ejemplo practivo

class Calculadora:
    def __init__(self,numero):
        self.n = numero
        self.datos = [0 for i in range(numero)]
    def ingresardato(self):
        self.datos = [int(input("Ingresar datos "+str(i+1)+ " = ")) for i in range(self.n)]

class op_basicas(Calculadora):
    def __init__(self):
        Calculadora.__init__(self,2)

    def suma(self):
       a,b, = self.datos
       s = a + b
       print("El resultado es: ",s)

    def resta(self):
       a,b, = self.datos
       s = a - b
       print("El resultado es: ",s)

    def producto(self):
       a,b, = self.datos
       s = a * b
       print("El resultado es: ",s)  
       
    def division(self):
       a,b, = self.datos
       s = a / b
       print("El resultado es: ",s)


    def modulo(self):
       a,b, = self.datos
       s = a % b
       print("El resultado es: ",s)

    def exponente(self):
       a,b, = self.datos
       s = a ** b
       print("El resultado es: ",s)   

class raiz(Calculadora):
    def __init__(self):
      Calculadora.__init__(self,1)

    def cuadrada(self):
        import math
        a, = self.datos
        print("El resultado es: ",math.sqrt(a))

ejemplo = raiz() #Objeto creado

print(ejemplo.ingresardato())
print(ejemplo.cuadrada())  