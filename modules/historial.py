from .accesos_a_datos import leer_historial

#Funcion para mostrar el historial
#recibe la ruta del archivo que almacena los registros
def mostrar_historial(ruta):
    
    #lee los datos del archivo y los almacena en la variable registro 
    registro = leer_historial(ruta)
    
    #Bucle que itera sobre la variable registro
    for dato, value in registro.items():
        
        #Muestra los datos del archivo
        print(f"\nFecha de ejecución: {dato}")
        
        print(f"Operacion: {value['operacion']} | Valores: [{value['valores'][0]}] - {value['valores'][1:]} | Resultado: {value['resultado']}")
    
    
    
