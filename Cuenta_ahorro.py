from Cuenta_bancaria import CuentaBancaria 

class CuentaAhorro(CuentaBancaria):
    def __init__(self, nombre_titular, dni_titular, fecha_nacimiento, saldo=0):
        super().__init__(nombre_titular, dni_titular, fecha_nacimiento, saldo) 
        self._tasa_interes = 0.001 
    
    def depositar(self, monto):
        if monto > 0:
            self._saldo += monto
            print(f"[C. Ahorro] Depósito exitoso. Saldo: {self.obtener_saldo()}")
        else:
            print("[C. Ahorro] El monto a depositar debe ser mayor a 0.")
    
    def extraer(self, monto):
        if monto <= self.obtener_saldo():
            self._saldo -= monto
            print(f"[C. Ahorro] Extracción exitosa. Saldo: {self.obtener_saldo()}")
        else:
            print("[C. Ahorro] Error: Saldo insuficiente.")

    def calcular_interes(self):
        interes_ganado = self.obtener_saldo() * self._tasa_interes
        self._saldo += interes_ganado
        print(f"[C. Ahorro] ¡Interés calculado! Se ganaron {interes_ganado:.2f}. Saldo final: {self.obtener_saldo():.2f}")
        return interes_ganado