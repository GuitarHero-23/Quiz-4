
import random as rd
from datetime import datetime as dt

nombres = ["Elio", "Aristoteles", "Jenner", "Fabrizio"]
def generar_nombre():
  nombre = rd.choice(nombres)
  return nombre

clases = ["Curandero", "Luchador", "Barbaro", "Soporte"]
def generar_clase():
  clase = rd.choice(clases)
  return clase

def generar_hp():
  hp = rd.randint(80,120)
  return hp

def mostrar_fecha():
  ahora = dt.now()
  dia = dt.now().day
  mes = dt.now().month
  ano = dt.now().year
  print(f"Fecha: {dia}/{mes}/{ano}")

print("=== GENERADOR DE AVENTURAS ===")
mostrar_fecha()
print()
print("=== HEROES GENERADOS ===")
print(f"Heroe 1: {generar_nombre()}. Clase: {generar_clase()}. HP: {generar_hp()}")
print(f"Heroe 2: {generar_nombre()}. Clase: {generar_clase()}. HP: {generar_hp()}")
print(f"Heroe 3: {generar_nombre()}. Clase: {generar_clase()}. HP: {generar_hp()}")