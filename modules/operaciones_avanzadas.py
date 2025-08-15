import math
import time
from config import ruta_registro_historial 
from .accesos_a_datos import registrar_operacion


#Funcion que devulve una funcion lambda
#funcion para calcular la ptencia de un numero
#Recibe como parametro el exponente
def potencia(exponente):
    
    #Devuelve una funcion lambda que hace la operacion
    return lambda base: base ** exponente


#Funcion para calcular la raiz cuadrada
#recibe como parametro el indice
def raiz(indice):
    
    #devuleve una funcion lambda que recibe como parametro el radicando y calcula la raiz
    return lambda radicando: radicando ** (1/indice)


#Funcion para elegir entre la operacion "Potencia" y "Raiz"
def calcular(**kwargs):
    
    #Bloque try
    try:
        
        #Condicional que verifica que el valor de la clave "operacion" sea igual a potencia 
        if kwargs["operacion"].lower() == "potencia":
            
            #Verifica que las claves "base" y "exponente"
            if "base" in kwargs and "exponente" in kwargs:
                
                #Calcula la fecha en que se inicia la operación
                fecha_eje = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
                
                #Operacion para calcular la potencia 
                resultado = kwargs["base"] ** kwargs["exponente"]
                
                
                #se llama la funcion registrar_operacion del modulo accesos_a_datos y se le coloca los argumentos necesarios para registrarlo en el historial
                registrar_operacion(ruta_registro_historial, fecha = fecha_eje, operacion = "calcular_potencia", valores = [kwargs["base"],kwargs["exponente"]], resultado = resultado)
                
                #Devuelve el resultado de la operació
                return resultado
            
            #En caso de que no esten las claves "base" y "exponente" se ejecuta este bloque
            else:
                #Muestra un mensaje informativo para que la primera condicion se cumpla
                print("Tienes que colocar el número base y el exponente")
        
        #Si no se cumple la condicion if, enotnces verifica que el valor de la clave "operacion" sea igual a "raiz" o "raíz"
        elif kwargs["operacion"].lower() == "raiz" or kwargs["operacion"].lower() == "raíz":
            
            #En caso de que se cumpla el condicional padre, este verifica que la clave "radicando" e "indice" existan en la variable kwargs
            if "radicando" in kwargs and "indice" in kwargs:
                
                #calcula la fecha de ejecucion
                fecha_eje = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
                
                #calcula la raiz
                resultado = kwargs["radicando"] ** (1/kwargs["indice"])
                
                #regista el nuevo registro en el historial 
                registrar_operacion(ruta_registro_historial, fecha = fecha_eje, operacion = "calcular_raíz", valores = [kwargs["radicando"],kwargs["indice"]], resultado = resultado)
                
                #Devuelve el resultado de la operación
                return resultado
            
            #Se ejecuta en caso de que el bloque if no se cumpla
            else:
            
                #Muestra un mensaje informativo para que la primera condicion se cumpla
                print("Tienes que colocar el número radicando y el indice")
                
    #Manejo de cualquier tipo de error
    except Exception as e:
        print(e)



#Funcion para calcular el logaritmo de un numero
def logaritmo(**kwargs):
    
    
    #Bloque try para menjo de excepciones
    try:
        
        #asigna el valor de la clave "base"
        base = kwargs["base"]
        
        #asigna el valor de la clave "numero"
        numero = kwargs["numero"]
        
        #Inicializa las variables
        logaritmo = 0
        repeticion = []


        #Calcula la fecha de ejecución
        fecha_eje = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        
        #Bucle que verifica que si la variable logaritmo es diferente a la variable numero
        while logaritmo != numero:
            
            #Agrega le numero base a la valiable repeticion
            repeticion.append(base)
            
            #Calcula el logaritmo
            logaritmo = base ** len(repeticion)
            
            if logaritmo > numero:
                
                print("No tiene solucion")
                break
        
        
        #regista el nuevo registro en el historial 
        registrar_operacion(ruta_registro_historial, fecha = fecha_eje, operacion = "Logaritmo", valores = [base, numero], resultado = len(repeticion))
        
        #Devuelve la longitud de la variable repetición
        return len(repeticion)
      
      
    #Manejo de error para el tipo de dato
    except ValueError:
        print("Tipo de datos no esperado")

    #Manejo de error si el proceso es interrumpido 
    except KeyboardInterrupt:
        print("Procesos detenido manualmente")

    #Manejo para otras excepciones
    except Exception as e:
        print("Error calculando: ",e)

#Funcion para calcular la factorizacion de un numero dado
def factorial(numero):
    try:
        
        #Calcula el tiempo de ejecución
        fecha_eje = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    
        #inicializamos la variable
        factorial = 1
    
        #Bucle que itera desde uno hasta el numero dado
        for num in range(1,numero+1):
        
            #Multiplica el valor de la variable factorial por el de la variable num
            factorial *= num
        
        #regista el nuevo registro en el historial 
        registrar_operacion(ruta_registro_historial, fecha = fecha_eje, operacion = "Factorial", valores = [numero], resultado = factorial)
     
    #Manejo de error para el tipo de dato
    except ValueError:
        print("Tipo de datos no esperado")

    #Manejo de error si el proceso es interrumpido 
    except KeyboardInterrupt:
        print("Procesos detenido manualmente")

    #Manejo para otras excepciones
    except Exception as e:
        print("Error calculando: ",e)

    else:
        return factorial
    


#calcular(operacion="raiz", radicando=8)   Devuelve 8  
#print(logaritmo(base = 7, numero = 343))
#factorial(5)

