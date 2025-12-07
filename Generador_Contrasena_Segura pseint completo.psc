
	Algoritmo Generador_Contrasena_Segura
	
		Definir largo, i, indice_aleatorio Como Entero;
		Definir usar_mayus, usar_minus, usar_digitos, usar_simbolos Como Logico;
		Definir contrasena_final, conjunto_total, temp_char Como Caracter;
		Definir faltantes Como Entero;
		Definir es_valido Como Logico;
		
	
		Definir SET_MAYUS, SET_MINUS, DIGITOS, SIMBOLOS Como Caracter;
		SET_MAYUS <- "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
		SET_MINUS <- "abcdefghijklmnopqrstuvwxyz";
		DIGITOS <- "0123456789";
		SIMBOLOS <- "!@#$%^&*()_+-=[]{};:|<>,./?";
		
		contrasena_final <- "";
		conjunto_total <- "";
		es_valido <- Verdadero;
		
		
		Escribir "--- Generador Seguro de Contraseñas ---";
		Escribir "Ingrese la longitud deseada (minimo 8): ";
		Leer largo;
		Escribir "Usar Mayúsculas? (V/F): "; Leer usar_mayus;
		Escribir "Usar Minúsculas? (V/F): "; Leer usar_minus;
		Escribir "Usar Dígitos? (V/F): "; Leer usar_digitos;
		Escribir "Usar Símbolos? (V/F): "; Leer usar_simbolos;
		
		
		Si largo < 8 Entonces
			Escribir "Error: La longitud mínima de la contraseña debe ser 8.";
			es_valido <- Falso;
		FinSi
		
		Si No usar_mayus Y No usar_minus Y No usar_digitos Y No usar_simbolos Entonces
			Escribir "Error: Debe seleccionar al menos un tipo de carácter.";
			es_valido <- Falso;
		FinSi
		
		
		Si es_valido Entonces
			
			
			Si usar_mayus Entonces
				
				indice_aleatorio <- Aleatorio(0, Longitud_largo - 1);
				contrasena_final <- contrasena_final + Subcadena(SET_MAYUS, indice_aleatorio, indice_aleatorio);
				conjunto_total <- conjunto_total + SET_MAYUS;
			FinSi
			
			Si usar_minus Entonces
				indice_aleatorio <- Aleatorio(0, Longitud(SET_MINUS) - 1);
				contrasena_final <- contrasena_final + Subcadena(SET_MINUS, indice_aleatorio, indice_aleatorio);
				conjunto_total <- conjunto_total + SET_MINUS;
			FinSi
			
			Si usar_digitos Entonces
				indice_aleatorio <- Aleatorio(0, Longitud(DIGITOS) - 1);
				contrasena_final <- contrasena_final + Subcadena(DIGITOS, indice_aleatorio, indice_aleatorio);
				conjunto_total <- conjunto_total + DIGITOS;
			FinSi
			
			Si usar_simbolos Entonces
				indice_aleatorio <- Aleatorio(0, Longitud(SIMBOLOS) - 1);
				contrasena_final <- contrasena_final + Subcadena(SIMBOLOS, indice_aleatorio, indice_aleatorio);
				conjunto_total <- conjunto_total + SIMBOLOS;
			FinSi
			
			
			faltantes <- largo- Longitud(contrasena_final); 
			
			Para i <- 1 Hasta faltantes Con Paso 1 Hacer
				
				indice_aleatorio <- Aleatorio(0, Longitud(conjunto_total) - 1);
				temp_char <- Subcadena(conjunto_total, indice_aleatorio, indice_aleatorio);
				contrasena_final <- contrasena_final + temp_char;
			FinPara
			
			
			
			
			
			Escribir "? Felicidades obtuvo su contraseña segura: ", contrasena_final;
        
    FinSi
FinAlgoritmo
