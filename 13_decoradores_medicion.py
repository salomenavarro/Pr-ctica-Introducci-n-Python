import time  
from subprocess import run
run("cls", shell=True) 

def medir_tiempo(func):
    def wrapper(*args, **kwargs):
        inicio = time.time()             
        resultado = func(*args, **kwargs) 
        fin = time.time()                 
        
        tiempo_transcurrido = fin - inicio
        print(f"La función '{func.__name__}' tardó: {tiempo_transcurrido:.4f} segundos.")
        
        return resultado  
    return wrapper


@medir_tiempo
def calculo_largo():
    print("Iniciando cálculo pesado...")
    suma = 0
    for i in range(10_000_000):
        suma += i
    return suma


resultado_final = calculo_largo()
print(f"Resultado del cálculo: {resultado_final}")