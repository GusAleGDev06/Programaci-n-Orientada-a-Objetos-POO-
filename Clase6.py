#Herencias
#Tipo Padre - Hijo
#Herencia - Ejemplo practivo - Test funcion integrada (isinstance) - Verifica la clase hijo al cual la herencia corresponde
#Calculadora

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

ejemplo2 = op_basicas()
ejemplo = raiz()

print(isinstance(ejemplo,raiz))
print(isinstance(ejemplo2,op_basicas))

#---------------------
#Herencia - Ejemplo practivo - Test funcion integrada (issubclass) - Verifica la clase padre al cual la herencia corresponde

print(issubclass(op_basicas,Calculadora))

#---------------------
#Herencia Multiple - Herencia Multinivel
#class Base_uno: - class Base_dos: - class DerivadoMultiple(Base_uno,Base_dos)
#SmartPhone - Herencia Multiple

class Telefono: 
    def __init__(self):
        pass
    def llamar(self):
        print("Llamando...")
    def ocupado(self):
        print("Ocupado...")

class Camara:
    def __init__(self):
        pass
    def fotografia(self):
        print("Tomando fotos...")   

class Reproduccion:
    def __init__(self):
        pass
    def reproduccion_de_musica(self):
        print("Reproduciendo musica...")   
    def reproductor_video(self):
        print("Reproduciendo video...")

class SmartPhone(Telefono,Camara,Reproduccion):
    def __del__(self): # Se usa el destructor __del__(self) - Para que el codigo entienda que esta clase no debe ejecutarse, se auto elimine
        print("Telefono apagado")

movil = SmartPhone()

print(dir(movil))
print(movil.fotografia())     
print(movil.llamar())  