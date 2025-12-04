from CuentaCorriente import CuentaCorriente

# Creo la primera cuenta a nombre de Juan Gómez
cuenta1 = CuentaCorriente("Juan Gómez", 500000)

# Creo la segunda cuenta a nombre de María López
cuenta2 = CuentaCorriente("María López", 300000)

# Muestro los datos iniciales de las cuentas
print("DATOS INICIALES")
print("Titular:", cuenta1.get_titular())
print("Número de cuenta:", cuenta1.get_numero_cuenta())
print("Saldo:", cuenta1.get_saldo())

print("----------------------------")

print("Titular:", cuenta2.get_titular())
print("Número de cuenta:", cuenta2.get_numero_cuenta())
print("Saldo:", cuenta2.get_saldo())

print("\n--- REALIZANDO OPERACIONES ---\n")

# Ingreso dinero a la cuenta de Juan
cuenta1.set_ingreso(200000)

# Retiro dinero de la cuenta de María
cuenta2.set_retiro(50000)

# Realizo una transferencia de Juan a María
CuentaCorriente.transferencia(cuenta1, cuenta2, 100000)

print("\n--- SALDOS FINALES ---\n")

print("Cuenta de Juan:")
print("Saldo final:", cuenta1.get_saldo())

print("----------------------------")

print("Cuenta de María:")
print("Saldo final:", cuenta2.get_saldo())
