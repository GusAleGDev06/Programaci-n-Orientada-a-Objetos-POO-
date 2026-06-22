#Clase Carro
#Metodo - Instancia de la clase

class Carro:
   def __init__(self,marca,color):
      self.marca = marca
      self.color = color
    
   def arrancar(self):
      return f"El {self.marca} de color {self.color} está arrancando. "

   def frenar(self):
      return f"El {self.marca} se ha detenido. "

mi_carro = Carro("Toyota", "rojo")
mi_carro2 = Carro("Renualt", "azul")      
       
print(mi_carro.arrancar())
print(mi_carro2.frenar())   

#---------------------
#Crear clase sin constructor

class CarroV2:

    def arrancar(self, marca, color):
      return f"El {marca} de color {color} está arrancando."

    def frenar(self, marca):
      return f"El {marca} se ha detenido."


mi_carro = CarroV2()
micarro2 = CarroV2()


print(mi_carro.arrancar(2, 3))
print(mi_carro2.frenar("El carro frenó"))

#---------------------
#Crear clase sin constructor - 2

class CarroV3:
   def arrancar(self):
      print("El carro arrancó")

mi_carrov3 = CarroV3()
mi_carrov3.arrancar()