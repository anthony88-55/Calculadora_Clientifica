import time
from config import ruta_registro_historial 
from .accesos_a_datos import registrar_operacion


#Funcion para convertir un numero a entero
def conversionEntero(valores):
    
    try:
        #Inicializa la variable
        values = []
        
        #Iterador sobre la variable valores
        for valor in valores:
            
            #Agrega los numeros a la variable values como enteros
            values.append(int(valor))
            
    #Manejo de errores
    except ValueError:
        print("Hay datos no esperados. Por favor solo ingresa números enteros")
    else:
        
        #Devuelve los datos en tipo int
        return values
 

#Funcion para sumar los valores
def sumar(*valores):
    try: 
        
        #Calcula la fecha de ejecución
        fecha_eje = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        
        #Asignamos los datos en la posicion 0 a la variable valoresInt
        valoresInt = valores[0]
        
        
        #Suma todos los valores
        resultado_ope = sum(valoresInt)
        
        #Obtiene el nombre de la funcion
        fun_name = sumar.__name__
        
        #Registra la operacion en el hostorial 
        registrar_operacion(ruta_registro_historial, fecha = fecha_eje, operacion = fun_name, valores = valoresInt, resultado = resultado_ope)
    
    
    #Manejo de errores para el tipo de datos
    except TypeError:
        
       print("Tipo de dato no esperado")
    
    #Manejo de errores por si el proceso es detenido por un comando del teclado
    except KeyboardInterrupt:
        
        print("Procesos detenido manualmente")
    
    
    #Se ejecuta si el bloque try no genera ningun error
    else: 
        
        #devuelve el resultado de la operación
        return resultado_ope

#Funcion para restar
def restar(a, b):
    
    try:
        
        #Calcula la fecha de ejecucion
        fecha_eje = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        
        #Operacion para restar
        resultado = a - b
        
        #Obtiene el nombre de la funcion 
        fun_name = restar.__name__
        
        #Registra los datos en el historial
        registrar_operacion(ruta_registro_historial, fecha = fecha_eje, operacion = fun_name, valores = [a,b], resultado = resultado)
    
    #Manejo de errores para el tipo de dato
    except TypeError:
        
        print("Tipo de dato no esperado")

    #Manejo para todos los posoble errores
    except Exception as e:
        
        print("Error:",e)
    
    #Bloque se que se ejecuta si el bloque try no genera ninguna excepcion
    else: 
        
        #Devuelve el resultado de la resta
        return resultado


#Funcion para multiplicar dos números
def multiplicar(a, b):
    try:
        #calcula el tiempo en que se ejecuta la operacion
        fecha_eje = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        
        #Operacion para multiplicar
        resultado = a * b
        
        #Obtiene el nombre de la funcion
        fun_name = multiplicar.__name__
        
        #Registra los datos en el hostirial
        registrar_operacion(ruta_registro_historial, fecha = fecha_eje, operacion = fun_name, valores = [a,b], resultado = resultado)

 
    #Manejo de errores para el tipo de dato
    except TypeError:
        
        print("Tipo de dato no esperado")
    
    #Manejo de errores por si el proceso es detenido por un comando del teclado
    except KeyboardInterrupt:
        
        print("Proceso detenido manualmente...")
    
    #Manejo para todos los posoble errores
    except Exception as e:
        
        print("Error:",e)
    
    #Bloque se que se ejecuta si el bloque try no genera ninguna excepcion
    else: 
        
        #Devuelve el resultado de la multiplicacion
        return resultado


#Funcion para dividir
def dividir(a, b):
    try:
        
        #Calcula la fecha de ejecicion
        fecha_eje = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        #Operación para dividir
        resultado = a / b
        
        #Obtiene el nombre de la funcion
        fun_name = dividir.__name__
        
        #Registra los datos en el historial
        registrar_operacion(ruta_registro_historial, fecha = fecha_eje, operacion = fun_name, valores = [a,b], resultado = resultado)
        
    #Manejo de error para la division entre 0
    except ZeroDivisionError:
        return "No se puede dividir entre cero. Por favor ingresa un numero diferente a cero"
    
    #Manejo de errores por si el proceso es detenido por un comando del teclado
    except KeyboardInterrupt:
        
        print("Proceso detenido manualmente...")
    
    #Manejo para todos los posoble errores
    except Exception as e:
        return f"Error desconocido: {e}"
    
    #Bloque se que se ejecuta si el bloque try no genera ninguna excepcion
    else:
        
        #Devuelve el resultado de la division
        return resultado


def promedio(*valores):
    
    try:
        conjunto = valores[0]
        resultado = sum(conjunto)/len(conjunto)
        
        fecha_eje = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        fun_name = promedio.__name__
        
        registrar_operacion(ruta_registro_historial, fecha = fecha_eje, operacion = fun_name, valores = [conjunto, sum(conjunto), len(conjunto)], resultado = resultado)
    
    #Manejo de errores por si el proceso es detenido por un comando del teclado
    except KeyboardInterrupt:
        
        print("Proceso detenido manualmente...")
    
    #Manejo para todos los posoble errores
    except Exception as e:
        return f"Error desconocido {e}"
    
    #Bloque se que se ejecuta si el bloque try no genera ninguna excepcion
    else:
        #Devuelve el resultado de la operacion
        return resultado


if __name__ == "__main__":
    """resultado = promedio(2,4,6)
    print(resultado)"""
    
    sumar([2,3,3])
