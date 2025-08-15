from importacion import sumar, restar, multiplicar, dividir,promedio, conversionEntero, raiz, potencia, calcular, mostrar_historial, ruta_registro_historial, logaritmo, factorial


def menú():
    print(
"""
1. Operacion basicas
2. Operaciones avanzadas
3. Historial
0. Salir
      
"""
    )
    opcion = int(input("\nIngresa la opción: "))

    return opcion


opcion = None
try:
    while opcion != 0 :
        
        opcion = menú()
       

        match opcion:
        
            case 1:
                operacion = None

                while operacion != 0:
                    print("\nOperaciones basicas")
                    print(
"""\n
1.Sumar
2.Restar
3.Multiplicar
4.Dividir
5.Promedio     
0.Regresar           
"""
                    )
                    operacion = int(input("\n\nIngresa la opción: "))
                    match operacion:
                    
                        case 1:
                            print("\n\nEstas sumando")

                            try:
                            
                    
                                    valores = input("\nIngresa los números separados por el signo +: ")
                    
                                    valores = valores.split("+")
                    
                                    valoresInt = conversionEntero(valores)
                    
                                    resultado = sumar(valoresInt)                     
            
                            except TypeError:
                              print("Error en el tipo de dato")
                            
                            except KeyboardInterrupt:
                                print("Proceso interumpido manualmente")
                                
                            except ValueError:
                                print("Ingresaste un dato no esperado. Intentalo nuevamente!")
                                
                            except Exception as e:
                               print("Error: ",e)
                               
                            else:
                                print("Resultado de la suma: ",resultado)
                                print("\n\n")
                                
                        case 2:
                            
                            try:
                                print("\nEstas restando")
                            
                                minuendo = int(input("\nIngresa el minuendo: "))
                                sustraendo = int(input("Ingresa el sustraendo: "))

                                diferencia = restar(minuendo, sustraendo)
                                
                            except TypeError:
                                print("Tipo de dato incorrecto")     
                            
                            except ValueError:
                                print("Ingresas un dato no esperado")
                                
                            except KeyboardInterrupt:
                                print("Proceso interumpido manualmente")
                            
                            except Exception as e:
                                print("Error desconocido: ", e)
                            else:
                                print("El resultado de la diferencia es: ", diferencia)       
                        
                        case 3:
                            try:
                                print("\nEstas multiplicando")
                                
                                multiplicando = int(input("Ingresa el multiplicando: "))
                                multiplicador = int(input("Ingresa el multiplicador: "))
                                
                                
                                producto = multiplicar(multiplicando, multiplicador)
                                
                            except TypeError:
                                print("Tipo de dato incorrecto")     
                            
                            except ValueError:
                                print("Ingresas un dato no esperado")
                                
                            except KeyboardInterrupt:
                                print("Proceso interumpido manualmente")
                            
                            except Exception as e:
                                print("Error desconocido: ", e)
                            else:
                                print("El resultado es: ", producto) 
                        
                        case 4:
                            
                            try:
                                
                                print("\nEstas diviendo")
                                
                                
                                dividiendo = int(input("Ingresa el dividiendo: "))
                                divisor = int(input("Ingresa el divisor: "))
                                                                
                                coeficiente = dividir(dividiendo, divisor)
                            except TypeError:
                                print("Tipo de dato incorrecto")     
                            
                            except ValueError:
                                print("Ingresas un dato no esperado")
                                
                            except KeyboardInterrupt:
                                print("Proceso interumpido manualmente")
                            
                            except Exception as e:
                                print("Error desconocido: ", e)
                            else:
                                print("El resultado de la division es: ", coeficiente) 
                        case 5:
                            try: 
                                print("\nEstas sacando el promedio")
                                
                                print("\nIngresa los numeros se parados por coma (,) para calcular el promedio")
                                conjuntoNumeros = input("Números: ")
                                conjuntoNumeros = conjuntoNumeros.split(",")
                                conjuntoNumerosInt = conversionEntero(conjuntoNumeros)
                                
                                resultado = promedio(conjuntoNumerosInt)
                                
                            except TypeError:
                                print("Tipo de dato incorrecto")     
                            
                            except ValueError:
                                print("Ingresas un dato no esperado")
                                
                            except KeyboardInterrupt:
                                print("Proceso interumpido manualmente")
                            
                            except Exception as e:
                                print("Error desconocido: ", e)
                            else:
                                print("El promedio de los números es: ", resultado)
                        case 0:
                            
                            print("saliendo...")
                            break
                        case _:
                            print("Opción Invalida")
            case 2:
                operacion = None
                
                while operacion != 0:
                    print("\nOperaciones avanzadas")
                    print(
"""\n
1. Raiz
2. Potencia
3. Operacion personalizada
4. Logaritmo
5. Factorial
0. Regresar

"""
                    )
                    
                    operacion =  int(input("Ingresa la opcion: "))
                    
                    match operacion:
                        
                        case 1:
                            try:
                                
                                print("\n\nEstas calculando la raiz")
                                
                                exponente = int(input("\nIngresa el exponente: "))
                                base = int(input("Ingresa la base: "))
                                
                                exp = raiz(exponente)
                                resultado = exp(base)
                                
                                
                            except TypeError:
                              print("Error en el tipo de dato")
                            
                            except KeyboardInterrupt:
                                print("Proceso interumpido manualmente")
                                
                            except ValueError:
                                print("Ingresaste un dato no esperado. Intentalo nuevamente!")
                                
                            except Exception as e:
                               print("Error: ",e)
                               
                            else:
                                print("Resultado la raiz es: ",resultado)
                                print("\n\n")
                        
                        case 2:
                            try:
                                
                                print("\n\nEstas calculando la potencia")
                                
                                indice = int(input("\nIngresa el indice: "))
                                radicando = int(input("Ingresa el radicando: "))
                                
                                ptn = potencia(indice)
                                resultado = ptn(radicando)
                                
                                
                            except TypeError:
                              print("Error en el tipo de dato")
                            
                            except KeyboardInterrupt:
                                print("Proceso interumpido manualmente")
                                
                            except ValueError:
                                print("Ingresaste un dato no esperado. Intentalo nuevamente!")
                                
                            except Exception as e:
                               print("Error: ",e)
                               
                            else:
                                print("Resultado la potencia es: ",resultado)
                                print("\n\n")

                        case 3:
                            try:
                                
                                print("\n\nOperación personalizada")
                                
                                print("\nOperaciones disponibles: Potencia, Raíz")
                                oprn = input("Ingresa el nombre de la operación: ")
                               
                                if oprn.lower() == "potencia":
                                    
                                    
                                    exponente = int(input("\nIngresa el exponente: "))
                                    base = int(input("Ingresa la base: "))
                                    resultado = calcular(operacion=oprn, exponente = exponente, base = base)
                                   
                                    
                                elif oprn.lower() == "raiz" or oprn.lower() == "raíz":
                                    indice = int(input("\nIngresa el indice: "))
                                    radicando = int(input("Ingresa el radicando: "))
                                    resultado = calcular(operacion=oprn, radicando = radicando, indice = indice)
                                
                                else:
                                    print("No existe esa operación")
                            except TypeError:
                              print("Error en el tipo de dato")
                            
                            except KeyboardInterrupt:
                                print("Proceso interumpido manualmente")
                                
                            except ValueError:
                                print("Ingresaste un dato no esperado. Intentalo nuevamente!")
                                
                            except Exception as e:
                               print("Error: ",e)
                            
                            else:
                                print("El resultado de la operacion es: ", resultado)

                        case 4:
                            
                            try: 
                                print("\nEstas calculando el logaritmo")
                            
                                base = int(input("Ingresa la base: "))
                                numero = int(input("Ingresa el numero: "))
                                resultado = logaritmo(base = base, numero = numero)
                            
                            except TypeError:
                              print("Error en el tipo de dato")
                            
                            except KeyboardInterrupt:
                                print("Proceso interumpido manualmente")
                                
                            except ValueError:
                                print("Ingresaste un dato no esperado. Intentalo nuevamente!")
                                
                            except Exception as e:
                               print("Error: ",e)
                            
                            else:
                                print("El resultado de la operacion es: ", resultado)
                        case 5:
                            try:
                                
                                print("\nEstas calculando el factorial")
                                
                                numero = int(input("Ingresa el número: "))
                                
                                resultado = factorial(numero)
                                
                            except TypeError:
                              print("Error en el tipo de dato")
                            
                            except KeyboardInterrupt:
                                print("Proceso interumpido manualmente")
                                
                            except ValueError:
                                print("Ingresaste un dato no esperado. Intentalo nuevamente!")
                                
                            except Exception as e:
                               print("Error: ",e)
                            
                            else:
                                print("El resultado de la operacion es: ", resultado)
            case 3: 
                      mostrar_historial(ruta_registro_historial)       
except KeyboardInterrupt:
    print("saliendo manuelmente" )
except ValueError:
    print("Ingresaste un dato no esperado. Intentalo otra vez!")
