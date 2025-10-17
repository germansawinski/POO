from Cuenta_ahorro import CuentaAhorro
from Cuenta_corriente import CuentaCorriente

def guardar_datos_en_txt(cuenta):
    contenido = f"""
    === RESUMEN DE CUENTA BANCARIA ===
    Tipo de Cuenta: {cuenta.__class__.__name__} 
    Titular: {cuenta._nombre_titular}
    DNI: {cuenta._dni_titular}
    Edad: {cuenta.obtener_edad()} años
    Saldo FINAL: {cuenta.obtener_saldo():.2f}
    """
    nombre_archivo = f"resumen_{cuenta.__class__.__name__}.txt"
    try:
        with open(nombre_archivo, 'w') as archivo:
            archivo.write(contenido)
        print(f"\n[ÉXITO] Los datos han sido guardados en el archivo: {nombre_archivo}")
    except Exception as e:
        print(f"\n[ERROR] No se pudo guardar el archivo. Detalle: {e}")

def iniciar_interaccion():
    print("=== ASISTENTE DE CREACIÓN DE CUENTAS ===")
    
    tipo = input("¿Qué tipo de cuenta desea crear? (1: Ahorro, 2: Corriente): ")
    
    if tipo not in ('1', '2'):
        print("Opción no válida.")
        return
    nombre = input("Ingrese el nombre del titular: ")
    dni = input("Ingrese el DNI del titular: ")
    fecha_nac = input("Ingrese la fecha de nacimiento (YYYY/MM/DD): ") 
    
    try:
        saldo_inicial = float(input("Ingrese el saldo inicial de la cuenta: "))
        monto_deposito = float(input("Ingrese el monto a depositar: "))
        monto_extraccion = float(input("Ingrese el monto a extraer: "))

        mi_cuenta = None
        
        if tipo == '1':
            mi_cuenta = CuentaAhorro(nombre, dni, fecha_nac, saldo_inicial)
            print("\n--- OPERACIONES DE CUENTA AHORRO ---")
            mi_cuenta.depositar(monto_deposito)
            mi_cuenta.extraer(monto_extraccion)
            
            print("\n--- CÁLCULO DE INTERÉS ---")
            mi_cuenta.calcular_interes()
        
        elif tipo == '2':
            limite = float(input("Ingrese el límite de extracción diario: "))
            mi_cuenta = CuentaCorriente(nombre, dni, fecha_nac, saldo_inicial, limite)
            
            print("\n--- OPERACIONES DE CUENTA CORRIENTE ---")
            mi_cuenta.depositar(monto_deposito)
            mi_cuenta.extraer(monto_extraccion)
            print("\n--- PRUEBA DEL LÍMITE ---")
            mi_cuenta.extraer(limite + 10) 

        if mi_cuenta:
            print(f"\nTitular: {mi_cuenta._nombre_titular}")
            print(f"Saldo FINAL: {mi_cuenta.obtener_saldo():.2f}")
            
            guardar = input("\n¿Desea guardar los datos finales en un archivo .txt? (s/n): ").lower()
            
            if guardar == 's':
                guardar_datos_en_txt(mi_cuenta)
            else:
                print("Datos no guardados. ¡Programa finalizado!")

    except ValueError:
        print("\n[ERROR] Ingrese un número válido para el saldo o montos, y asegúrese que la fecha sea 'YYYY/MM/DD'.")
    except Exception as e:
        print(f"\n[ERROR] Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    iniciar_interaccion()