from subprocess import run
run("cls", shell=True) 

class CuentaBanco:
    def __init__(self, propietario, balance_inicial):
        self.propietario = propietario        
        self.__balance = balance_inicial 
        
    def deposito(self, valor):
        if valor > 0:
            self.__balance += valor
        return self.revisar_saldo()
                
    def retiro(self, valor):
        if 0 < valor <= self.__balance:
            self.__balance -= valor
        else:
            return "Saldo insuficiente o monto invalid"
        return self.revisar_saldo()

    def revisar_saldo(self):
        return f"Su saldo actual es: ${self.__balance:.2f}"

    def aplicar_interes(self, tasa):
        if tasa > 0:
            ganancia = self.__balance * (tasa / 100)
            self.__balance += ganancia
            return f"Se aplicó un interes de la {tasa}%. {self.revisar_saldo()}"
        else:
            return "La tasa de interes debe ser mayor a cero."



cliente1 = CuentaBanco("Salome", 1000)

print(f"Propietario: {cliente1.propietario}")
print(cliente1.revisar_saldo())
print("-----------------------------------")

print(cliente1.deposito(500))


print(cliente1.aplicar_interes(5))