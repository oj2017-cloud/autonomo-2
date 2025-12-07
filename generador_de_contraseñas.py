import random
import string

def generar_contrasena_detallada():
    """
    Implementa la lógica secuencial para generar la contraseña segura, solicitando
    parámetros al usuario por consola.
    """
    
    # --- DEFINICIÓN DE SETS ---
    
    SET_MAYUS = string.ascii_uppercase
    SET_MINUS = string.ascii_lowercase
    DIGITOS = string.digits
    SIMBOLOS = string.punctuation
    
    # Inicialización de variables
    contrasena_final = ""
    conjunto_total = ""
    es_valido = True
    largo = 0 
    
    # --- ENTRADA DE DATOS ---
    
    print("--- Generador Seguro de Contraseñas ---")
    
    # 1. Leer Largo y validar que sea un número
    while True:
        try:
            largo = int(input("Ingrese la longitud deseada (mínimo 8): "))
            break
        except ValueError:
            print("ERROR: La longitud debe ser un número entero. Intente de nuevo.")
            
    # 2. Leer Opciones 
    respuesta_mayus = input("Usar Mayúsculas? (S/N): ").upper()
    respuesta_minus = input("Usar Minúsculas? (S/N): ").upper()
    respuesta_digitos = input("Usar Dígitos? (S/N): ").upper()
    respuesta_simbolos = input("Usar Símbolos? (S/N): ").upper()

    # Convertir las respuestas a lógica (True/False)
    usar_mayus = (respuesta_mayus == 'S')
    usar_minus = (respuesta_minus == 'S')
    usar_digitos = (respuesta_digitos == 'S')
    usar_simbolos = (respuesta_simbolos == 'S')
    
    
    # --- VALIDACIÓN DE REQUISITOS ---
    
    # 3.1. Validación de Longitud 
    if largo < 8:
        print("Error: La longitud mínima de la contraseña debe ser 8.")
        es_valido = False
    
    # 3.2. Validación de Caracteres Seleccionados
    if not usar_mayus and not usar_minus and not usar_digitos and not usar_simbolos:
        print("Error: Debe seleccionar al menos un tipo de carácter.")
        es_valido = False
    
    
    # --- GENERACIÓN DEL CUERPO ---
    
    if es_valido:
        
        # 4.1. Garantizar al menos un carácter de cada tipo seleccionado
        
        if usar_mayus:
            indice_aleatorio = random.randrange(0, len(SET_MAYUS))
            contrasena_final = contrasena_final + SET_MAYUS[indice_aleatorio]
            conjunto_total = conjunto_total + SET_MAYUS
        
        if usar_minus:
            indice_aleatorio = random.randrange(0, len(SET_MINUS))
            contrasena_final = contrasena_final + SET_MINUS[indice_aleatorio]
            conjunto_total = conjunto_total + SET_MINUS
            
        if usar_digitos:
            indice_aleatorio = random.randrange(0, len(DIGITOS))
            contrasena_final = contrasena_final + DIGITOS[indice_aleatorio]
            conjunto_total = conjunto_total + DIGITOS
            
        if usar_simbolos:
            indice_aleatorio = random.randrange(0, len(SIMBOLOS))
            contrasena_final = contrasena_final + SIMBOLOS[indice_aleatorio]
            conjunto_total = conjunto_total + SIMBOLOS
            
        
        # 4.2. Relleno del resto de la longitud
        
        longitud_actual = len(contrasena_final)
        faltantes = largo - longitud_actual
        
        # Bucle For para rellenar
        for i in range(faltantes):
            indice_aleatorio = random.randrange(0, len(conjunto_total))
            temp_char = conjunto_total[indice_aleatorio]
            contrasena_final = contrasena_final + temp_char 
        
        
        # 4.3. Mezcla/Shuffle final (Asegurar la aleatoriedad posicional)
        
        # Convertimos la cadena a lista para poder mezclar los elementos
        lista_desordenada = list(contrasena_final)
        random.shuffle(lista_desordenada) 
        
        # Unimos la lista mezclada de nuevo a una cadena
        contrasena_final = "".join(lista_desordenada)
        
        
        # --- SALIDA DEL RESULTADO ---
        
        print("\n¡Felicidades, obtuvo su contraseña segura!")
        print("Contraseña Generada:", contrasena_final)

if __name__ == "__main__":
    generar_contrasena_detallada()