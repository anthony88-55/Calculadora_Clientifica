#importamos el modulo json para almacenar datos en un  archivo json
import json 
from collections import OrderedDict
from config import limite


#Funcion para leer los datos del archivo json 
#Recibe como argumento la ruta del archivo
def leer_historial(ruta_historial):
    
    #lee los datos del achivo
    with open(ruta_historial, "r") as archivo_historial:
        
        #Lee los datos datos del json y lo convierte en un objeto python que almacena en la variable historial en formato de diccionario
        historial = json.load(archivo_historial)
    
    #Devuelve la variable historial
    return historial
        

#Funcion que escribe en el archivo json
#Recibe como argumento la ruta del archivo y la varible que con los registros actualizados del historial
def escribir_historial(ruta_historial, historial):
    
    #accede al archivo en modo escritura
    with open(ruta_historial, "w") as archivo_historial:
        
        #comvierte el diccionario en una cadena json y lo escribe en el archivo
        json.dump(historial, archivo_historial, indent=4)
        
   
#Funcion para registrar el historial en el archivo json especificado
#Recibe la ruta del archivo y los detalles de la operacion
def registrar_operacion(ruta, **kwrags):
    
    #Bloque try para manejo de excepciones 
    try: 
        
        #Accede a la funcion leer_historial y almacena loq ue devuelve en la variable historial
        historial = leer_historial(ruta)
    
        #en la variable historial buscamos la fecha, si no existe crea un nuevo registro con los detalles de la operacion 
        historial[kwrags["fecha"]] = {"operacion":kwrags["operacion"], "valores":kwrags["valores"], "resultado": kwrags["resultado"]}
        
        #Aseguramos orden por fecha
        historial_ordenado = OrderedDict(sorted(historial.items()))
        
        #Eliminar los registros a 5
        while len(historial_ordenado) > limite:
            
            #elimina el primer registro el archivo
            historial_ordenado.popitem(last=False) 
    
    #Excpcion por si hay una clave que no deberia estar
    except KeyError:
        print("Una de las claves no existe, revisa el modulo 'accesos_a_datos'")
    
    #Excepcion para otros posibles errores
    except Exception as e:
        print("Error en el proceso:", e)
    
    #Se ejecuta si el bloque try no generta ningun error
    else:
        #Escribe los registros actualizados en el archivo
        escribir_historial(ruta, historial_ordenado)


    

if __name__ == "__min__":
    #registrar_operacion("C:/Users/antho/OneDrive/Documentos/Python Scripts/Limpieza de datos con python y pandas/clases/proyectos/Calculadora_cientifica/data/registro_operaciones.json")
    """cadena= ["1","2"]

    print(int(cadena))"""