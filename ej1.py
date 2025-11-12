#solicitar datos a el usuario
nombre = input("¿cual es tu nombre?")
año_nacimiento = int(input("¿en que año naciste?"))
# calcular edad (año actual aproximado:2024)
año_actual = 2024
edad = año_actual - año_nacimiento
# verificar mayoria de edad
es_mayor = edad >= 18
# mostrar resultado por consola
print(f"hola {nombre}, tienes aproximadamente {edad} años.")
if es_mayor:
    print("eres mayor de edad.")
else:
    print("eres menor de edad")
