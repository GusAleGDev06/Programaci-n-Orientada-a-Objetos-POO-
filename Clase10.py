#Encapsulación - Ocultación de datos - Es el ocultamiento de datos del estado interno
#Encapsulamiento: 

class Cliente:
    def __init__(self):
        self.__codigo = 4321 #Atributo: Dato variable que describe estado de un objeto

    def __cuenta(self): #Método: Son las acciones (funciones) que el objeto puede realizar
        print("Cuenta de procesamiento")    

    def getcodigo(self):
        return self.__codigo

#Como acceder al atributo codigo, que se encuentra protegido? - objeto._nombreclase__nombre atributo

persona = Cliente()  
print(persona._Cliente__codigo)

#Como acceder al método cuenta, que se encuentra protegido? - objeto._Clase__metodo

persona._Cliente__cuenta()

#Los atributos son los datos (variables) que describen el estado de un objeto, mientras que los métodos son las acciones (funciones) que el objeto puede realizar o que modifican su estado

#---------------------
#Método super() - Se utiliza para llamar métodos definidos

class Mamifero:
    def __init__(self,nombre):
        print(nombre,"Es un animal de sangre caliente")

class Leon(Mamifero):
    def __init__(self):
        print("El leon es un animal de cuatro patas, mamifero")
        super().__init__("Simba") #Se da enfasis a la clase secundaria
        Mamifero.__init__(self,"Simba") #Se da enfasis a la clase padre, clase primaria - Clase de herencia multiple

nuevo_leon = Leon()

#---------------------
#Propiedades - propiedades() - Set - Get - Del

class Empleado:
    def __init__(self,nombre,salario):
        self.__nombre = nombre
        self.__salario = salario

    #Funcion get - Obtener el valor del atributo
    def __getnombre(self):
        return self.__nombre
    
    def __getsalario(self):
        return self.__salario

    #Funcion set - Establecer el valor del atributo
    def __setnombre(self,nombre):
        self.__nombre = nombre

    def __setsalario(self,salario):
        self.__salario = salario

    #Funcion del - Eliminar el valor del atributo
    def __delnombre(self):
        del self.__nombre  

    def __delsalario(self):
        del self.__salario

#Para que funcione esta linea de codigo, se debe modificar el nombre de las funciones, desencapsular la funcion Set - Get - Del
        """"
empleado_uno = Empleado("Alejandro",3000)
print(empleado_uno.getnombre(),",",empleado_uno.getsalario())  

#Modificar valores con #Funcion set

empleado_uno.setnombre("Gustavo")  
print(empleado_uno.getnombre(),",",empleado_uno.getsalario())  
"""

#---------------------
#Métodos se basan en las propiedas - propiedad()
#Se recomienda para procesos de validacion unicamente
#property

    nombre = property(fget=__getnombre,
                      fset=__setnombre,
                      fdel= __delnombre,
                      doc = 'Soy la propiedad del "nombre"')
    
    salario = property(fget=__getsalario)

empleado_uno = Empleado("Alberto",5000)
empleado_uno.nombre = "Sara"

#print(empleado_uno.nombre,empleado_uno.salario) #Se llama directamente a la Funcion set, se cambia el valor de "Alberto" a "Sara"
help(empleado_uno)