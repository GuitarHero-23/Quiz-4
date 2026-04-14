hp_heroe = 100
hp_enemigo = 50

def calcular_dano(ataque, defensa):
    dano = ataque - defensa
    if dano < 0:
        dano = 0
    return dano

def aplicar_dano(hp_actual, dano):
    hp = hp_actual - dano
    if hp < 0:
        hp = 0
    return hp

def mostrar_estado(nombre, hp, hp_max=100):
    print(f"Nombre: {nombre}\nHP: {hp}\nHP Max: {hp_max}")

def realizar_ataque(atacante, defensor, dano):
    print(f"{atacante} ataca a {defensor} por {dano} de daño!!!")
    
print("=== ESTADO INICIAL ===")
print(f"Heroe: {hp_heroe}/100\nEnemigo: {hp_enemigo}/100")
print()
x = calcular_dano(25, 10)
realizar_ataque("Heroe", "Enemigo", x)
y = aplicar_dano(hp_enemigo, x)
mostrar_estado("Enemigo", y, 100)
print()
z = calcular_dano(25, 10)
realizar_ataque("Heroe", "Enemigo", z)
a = aplicar_dano(y, z)
mostrar_estado("Enemigo", a, 100)