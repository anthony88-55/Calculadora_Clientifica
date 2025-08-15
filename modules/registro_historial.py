import json

#funcion para registrar los datos en el archivo
#Recibe como parametro la ruta del archivo histotial y la variable que almacena las operaciones
def registrarOperacion(ruta_registro_historial, historiaOperaciones):
    
    #Escribe en el archivo especificado los registros
    with open(ruta_registro_historial, "w") as archivo:
        
        #Convierte el objeto python en una cadena json y lo escribe en el archivo
        json.dump(historiaOperaciones, archivo, indent=4)

#Funcion para leer los datos del archivo json 
#Recibe como parametro la ruta del archivo
def leerOperacion(ruta_registro_historial):
    with open(ruta_registro_historial, "r") as archivo:
        #Lee los datos datos del json y lo convierte en un objeto python que almacena en la variable historial en formato de diccionario
       datos = json.load(archivo)
       
    return datos
        