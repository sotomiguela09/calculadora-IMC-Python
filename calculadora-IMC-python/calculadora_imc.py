#programa para calcular el indice de masa corporal imc
#calcula el indice de masa corporal  y muestra la categoria correspondiente 
#creado por BrandecoDE
#13/2/2026
#creo los archivos y pogo datos generales para sabe de que se trata y ccomo usarla

#pedimos los datos al usuario #pedimos peso en kilogramos
peso = float (input("por favor escribe tu peso en kilogramos:"))

#pedimos estatura en metros
estatura = float(input("ahora escribe tu altura en metros:"))
#la formula para calcular el indice de masa corporal es peso dividido por estatura al cuadrado
imc = peso/(estatura**2)
#**INDICA ELEVADO A
#mostrar el resultado
print("/nTu indice de masa corporal es :", round(imc, 2))
#round redondear a 2

#clasificar el resultado
#usaremos condiciones para clasificar el resultado
print ("categoria segun la OMS")

if imc < 18.5:
    print("-estas bajo peso")
elif 18.5<=imc<25:
    print("-peso normal")
elif 25<=imc<30:
    print("-sobrepeso")
else:
   print ("-obesidad")
   
   #estoy haciendo el uso de elif, if y else para decidir
   #que mensaje mostrar segun el valor del IMC cada condicion 
   #revisa una categoria diferente
    
