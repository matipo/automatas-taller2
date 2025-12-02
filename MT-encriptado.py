import time


# Alfabetos
letras = "abcdefghijklmnopqrstuvwxyz"
numeros = "0123456789"

# Variables de estado
cinta = []
cabezal = 0
estado = 'q0'
reglas = {}

# Función auxiliar para la letra siguiente (z -> a)
def siguiente_letra(caracter):
    if caracter == 'z': return 'a'
    if caracter in letras:
        idx = letras.index(caracter)
        return letras[idx + 1]
    return caracter

def cargar_reglas_diagrama():

    global reglas
    
    # --- ESTADO q0: Inicio ---
    # Si leo vacio (#), avanzo buscando el numero
    reglas[('q0', '#')] = ('q0', '#', 1)
    # Si encuentro un numero, cambio a estado 'buscar_unidad' para ir al final del numero
    for n in numeros:
        reglas[('q0', n)] = ('q_buscar_unidad', n, 1)

    
    # Mientras vea numeros, sigo avanzando
    for n in numeros:
        reglas[('q_buscar_unidad', n)] = ('q_buscar_unidad', n, 1)
    #
    for x in letras + "#":
        reglas[('q_buscar_unidad', x)] = ('q_restar', x, -1)

    
    for n in "123456789":
        resta = str(int(n) - 1)
        reglas[('q_restar', n)] = ('q_ir_texto', resta, 1)
    
   
    reglas[('q_restar', '0')] = ('q_acarreo', '9', -1)
    
    
    reglas[('q_restar', '#')] = ('q_fin', '#', 1)

   
    for n in "123456789":
        resta = str(int(n) - 1)
        reglas[('q_acarreo', n)] = ('q_ir_texto_reset', resta, 1)
    
    # Si veo otro cero, lo vuelvo 9 y sigo a la izquierda.
    reglas[('q_acarreo', '0')] = ('q_acarreo', '9', -1)
    
    # Si se acaba el numero (#), terminamos.
    reglas[('q_acarreo', '#')] = ('q_fin', '#', 1)

   
    for n in numeros:
        reglas[('q_ir_texto_reset', n)] = ('q_ir_texto_reset', n, 1)
    for l in letras:
        reglas[('q_ir_texto_reset', l)] = ('q_encriptar', l, 0) # Quieto para cambiar estado

    for n in numeros:
        reglas[('q_ir_texto', n)] = ('q_ir_texto', n, 1)
    
   
    for l in letras:
        nueva = siguiente_letra(l)
        reglas[('q_ir_texto', l)] = ('q_encriptar', nueva, 1)

    
    for l in letras:
        nueva = siguiente_letra(l)
        reglas[('q_encriptar', l)] = ('q_encriptar', nueva, 1)
    
    
    reglas[('q_encriptar', '#')] = ('q_volver', '#', -1)

  
    for x in letras + numeros:
        reglas[('q_volver', x)] = ('q_volver', x, -1)
    
    # Cuando toco el # del principio, avanzo uno y reinicio el ciclo (q0)
    reglas[('q_volver', '#')] = ('q0', '#', 1)



def imprimir_estado_actual():
    # Esta funcion dibuja la cinta y la flechita ^
    cinta_str = "".join(cinta)
    flecha = " " * cabezal + "^" 
    print(f"\n[Estado: {estado}]")
    print(f"CINTA:  {cinta_str}")
    print(f"CABEZA: {flecha}")

def ejecutar_paso():
    global cinta, cabezal, estado
    
    
    if cabezal < 0:
        cinta.insert(0, '#')
        cabezal = 0
    elif cabezal >= len(cinta):
        cinta.append('#')

    
    simbolo_leido = cinta[cabezal]
    
    
    clave = (estado, simbolo_leido)
    
    if clave in reglas:
        # Extraer la instruccion
        nuevo_estado, escribir, movimiento = reglas[clave]
        
       
        dir_str = "Derecha" if movimiento == 1 else "Izquierda"
        if movimiento == 0: dir_str = "Quieto"
        
        print(f">> REGLA: Leo '{simbolo_leido}' -> Escribo '{escribir}', Muevo {dir_str}, Voy a '{nuevo_estado}'")
        
        # Aplicar cambios
        cinta[cabezal] = escribir
        estado = nuevo_estado
        cabezal += movimiento
        return True
    else:
        print(f">> FIN: No hay regla para ({estado}, '{simbolo_leido}'). La maquina se detiene.")
        return False


print("=== SIMULADOR DE MÁQUINA DE TURING (Visual) ===")

#  Ingreso de datos
txt = input("Ingrese el texto (solo letras minusculas): ")
desp = 0

while True:
    num_str = input("Ingrese desplazamiento (2 al 13): ")
    if num_str.isdigit():
        val = int(num_str)
        if 2 <= val <= 13:
            desp = val
            break
    print("Error: Ingrese un numero valido entre 2 y 13.")

# Preparar Cinta
# Formato I: ###NUMEROTEXTO###
entrada_interna = str(desp) + txt
cinta = list("###" + entrada_interna + "###")
cabezal = 0 # Inicio en el primer #

# 3. Cargar logica
cargar_reglas_diagrama()

# 4. Bucle de ejecucion visual
print("\nINICIANDO SIMULACION PASO A PASO...")
print("(Presiona ENTER para ver la secuencia rapida o modifica el time.sleep)")
time.sleep(1)

pasos_totales = 0
continuar = True

while estado != 'q_fin' and continuar:
    imprimir_estado_actual()
    continuar = ejecutar_paso()
    pasos_totales += 1
    
    time.sleep(0.1) 

print("\n" + "="*40)
print(f"PROCESO TERMINADO EN {pasos_totales} PASOS")
print(f"Cinta Final: {''.join(cinta)}")
print("="*40)