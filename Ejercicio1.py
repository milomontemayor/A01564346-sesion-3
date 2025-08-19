import math

num1= int(input("Dame un número entero: "))
num2= float(input("Dame un número décimal: "))

#Hipotenusa de un numero triangulo rectangulo con catetos
h= math.hypot(num1,num2)
print("Hipotenusa: ",h)

#Constantes
print("Número Pi: ",math.pi)
print("Número e: ",math.e)

#Potencia y raices 
print("Raíz cuadrada de Num 1: ",math.sqrt(num1))
print("Raíz cuadrada de Num 2: ",num1**(0.5))

print("Cubo de Num 2: ",math.pow(num2,3))
print("Cubo de Num 3 :",num2**3)

if(num1>num2):
    diferencia=num1-num2
    print("Num 1 es mayor que Num 2 por: ",diferencia)
elif(num1<num2):
    print("Num 2 es amyor que Num 1")
else:
    print("Num 1 es igual que Num 2")