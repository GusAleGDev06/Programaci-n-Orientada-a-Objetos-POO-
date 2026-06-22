#Conversor de Fahrenheit - Celsius / Celsius - Fahrenheit

temperatura = float(input("Ingrese Temperatura:"))
escala = input("Es Fahrenheit(f) o es Celsius ").lower()

if escala == "f":
    Celsius = (temperatura - 32) * 5/9
    print(Celsius)
elif escala == "c":
     Fahrenheit = temperatura * 1.8 + 32
     print(Fahrenheit)
else:
     print("Escala incorrecta")

#------------------

#Metodo - Herencia 
# pass - Se usa para dejar la clase vacia y luego dar valor por medio del objeto

class Nombre:
    pass

Daniel = Nombre()
Carol = Nombre()

#objeto.atributo = valor

Daniel.edad = 30
Daniel.sexo = "masculino"
Daniel.pais = "Bolivia"

Carol.edad = 25
Carol.sexo = "femenino"
Carol.pais = "Colombia"

print(Carol.edad)
print(Daniel.pais)
print(Daniel.edad)


