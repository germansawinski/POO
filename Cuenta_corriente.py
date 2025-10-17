from Cuenta_bancaria import CuentaBancaria 

class CuentaCorriente(CuentaBancaria):
    def __init__(self, nombre_titular, dni_titular, fecha_nacimiento, saldo=0, limite_extraccion = 500):
        super().__init__(nombre_titular, dni_titular, fecha_nacimiento, saldo) 
        self._limite_extraccion = limite_extraccion
        
    def depositar(self, monto):
        if monto > 0:
            self._saldo += monto
            print(f"[C. Corriente] Depósito exitoso. Saldo: {self.obtener_saldo()}")
        else:
            print("[C. Corriente] El monto a depositar debe ser mayor a 0.")

    def extraer(self, monto):
        if monto <= self.obtener_saldo() and monto <= self._limite_extraccion:
            self._saldo -= monto
            print(f"[C. Corriente] Extracción exitosa. Saldo: {self.obtener_saldo()}")
        elif monto > self._limite_extraccion:
            print(f"[C. Corriente] Error: El monto excede el límite de extracción de {self._limite_extraccion}.")
        else:
            print("[C. Corriente] Error: Saldo insuficiente.")