import random

# Creo la clase CuentaCorriente
class CuentaCorriente:
    
    def __init__(self, titular, saldo):
        # Defino los atributos privados de la cuenta
        self.__titular = titular
        self.__numero_cuenta = random.randint(100000, 999999)
        self.__saldo = saldo

    # Este método me permite consultar el saldo de la cuenta
    def get_saldo(self):
        return self.__saldo

    # Este método me permite consultar el nombre del titular
    def get_titular(self):
        return self.__titular

    # Este método me permite consultar el número de cuenta
    def get_numero_cuenta(self):
        return self.__numero_cuenta

    # Este método me permite ingresar dinero a la cuenta
    def set_ingreso(self, monto):
        if monto > 0:
            self.__saldo += monto
            print("Ingreso realizado correctamente.")
        else:
            print("El monto a ingresar debe ser positivo.")

    # Este método me permite retirar dinero validando saldo suficiente
    def set_retiro(self, monto):
        if monto > 0 and monto <= self.__saldo:
            self.__saldo -= monto
            print("Retiro realizado correctamente.")
        else:
            print("No hay saldo suficiente para realizar el retiro.")

    # Este es un método estático para hacer transferencias entre cuentas
    @staticmethod
    def transferencia(cuenta_origen, cuenta_destino, monto):
        if monto > 0 and monto <= cuenta_origen.get_saldo():
            cuenta_origen.set_retiro(monto)
            cuenta_destino.set_ingreso(monto)
            print("Transferencia realizada correctamente.")
        else:
            print("No se pudo realizar la transferencia por saldo insuficiente.")
