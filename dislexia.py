import sys
import time
import random
import os


# ─────────────────────────────────────────
#  Efectos de escritura y borrado
# ─────────────────────────────────────────

def typing_effect(text, delay=0.09):
    """Escribe texto caracter a caracter con variación aleatoria (simula manos humanas)."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay + random.uniform(-0.02, 0.05))


def delete_effect(n, delay=0.06):
    """Borra n caracteres hacia atrás, uno por uno."""
    for _ in range(n):
        sys.stdout.write('\b \b')
        sys.stdout.flush()
        time.sleep(delay + random.uniform(0, 0.03))


def print_error(msg):
    """Imprime un mensaje de error con estilo de bash."""
    print(f"\n\033[31m{msg}\033[0m")


def print_warn(msg):
    """Imprime un mensaje de advertencia / estado interno."""
    print(f"\033[33m{msg}\033[0m")


def print_ok(msg):
    """Imprime un mensaje de éxito."""
    print(f"\033[32m{msg}\033[0m")


def clear_line():
    """Limpia la línea actual del terminal."""
    sys.stdout.write('\r' + ' ' * 60 + '\r')
    sys.stdout.flush()


def show_mood(frustration_pct):
    """Muestra una barra ASCII de frustración."""
    total = 20
    filled = int(total * frustration_pct / 100)
    empty = total - filled

    if frustration_pct < 30:
        color = '\033[32m'   # verde
        label = 'tranquilo'
    elif frustration_pct < 55:
        color = '\033[33m'   # amarillo
        label = 'inquieto...'
    elif frustration_pct < 75:
        color = '\033[33m'   # naranja simulado
        label = 'frustrado >:('
    elif frustration_pct < 90:
        color = '\033[31m'   # rojo
        label = 'muy frustrado!'
    else:
        color = '\033[35m'   # magenta
        label = '!! COLAPSO !!'

    bar = f"{color}[{'█' * filled}{'░' * empty}] {frustration_pct}% — {label}\033[0m"
    print(f"  frustracion: {bar}")


# ─────────────────────────────────────────
#  Simulación principal
# ─────────────────────────────────────────

PROMPT = "user@terminal:~$ "


def simulate_dyslexia():
    """
    Simula una sesión de terminal donde un programador con dislexia
    intenta escribir 'World' cuatro veces fallando en cada intento,
    hasta simplificar el comando para obtener algo que funcione.
    """

    os.system('clear' if os.name == 'posix' else 'cls')

    print("\033[90m# python3 dislexia.py\033[0m")
    print()
    time.sleep(0.6)

    # ── intento 1: Wrold ────────────────────────────────────────────
    print("  intento 1/4")
    show_mood(22)
    print()

    sys.stdout.write(PROMPT)
    sys.stdout.flush()
    typing_effect('echo "Hello ')
    time.sleep(0.18)
    typing_effect('Wrold"', delay=0.10)   # error: letras transpuestas
    time.sleep(0.65)

    # "ejecutar" el comando
    print()
    print_error('bash: Wrold: command not found')
    time.sleep(0.9)

    # ── intento 2: Wolrd ────────────────────────────────────────────
    print("\n  intento 2/4")
    show_mood(50)
    print()

    sys.stdout.write(PROMPT)
    sys.stdout.flush()
    typing_effect('echo "Hello ')
    time.sleep(0.24)
    typing_effect('Wolrd"', delay=0.11)   # otro transposición
    time.sleep(0.75)

    print()
    print_error('bash: Wolrd: command not found')
    print_warn('[ error de procesamiento: la mente se siente cansada ]')
    time.sleep(1.0)

    # ── intento 3: Wodrl ────────────────────────────────────────────
    print("\n  intento 3/4")
    show_mood(78)
    print()

    sys.stdout.write(PROMPT)
    sys.stdout.flush()
    typing_effect('echo "Hello ')
    time.sleep(0.35)
    typing_effect('Wodrl"', delay=0.12)   # frustración aumentando — más lento
    time.sleep(0.90)

    print()
    print_error('bash: Wodrl: command not found')
    print_error('error: intento 3 fallido — respira.')
    time.sleep(1.1)

    # ── intento 4: Wrodl — colapso ──────────────────────────────────
    print("\n  intento 4/4")
    show_mood(95)
    print()

    sys.stdout.write(PROMPT)
    sys.stdout.flush()
    typing_effect('echo "Hello ')
    time.sleep(0.50)
    typing_effect('Wrodl"', delay=0.13)   # escritura más vacilante
    time.sleep(1.10)

    print()
    print_error('bash: Wrodl: command not found')
    print_error('bash: Wrold / Wolrd / Wodrl / Wrodl — ninguno funciona')
    print()
    print_warn('[ pausa. 30 segundos. respirar. se que se hacerlo. ]')
    print()
    time.sleep(2.0)

    # ── solución simplificada ────────────────────────────────────────
    print("  solucion")
    show_mood(15)
    print()

    sys.stdout.write(PROMPT)
    sys.stdout.flush()

    # Borrar 'Hello ' antes de simplificar — retrocede sobre el intento anterior
    # (en terminal real ya estamos en nueva línea; aquí lo reescribimos limpio)
    typing_effect('echo "Hi"', delay=0.105)
    time.sleep(0.55)

    print()
    print_ok('Hi')
    print_ok('[ funciona. simple. hoy fue suficiente. ]')
    print()
    time.sleep(0.4)

    # prompt final inactivo
    sys.stdout.write(PROMPT)
    sys.stdout.flush()
    time.sleep(3.5)
    print()


# ─────────────────────────────────────────
#  Loop principal
# ─────────────────────────────────────────

if __name__ == "__main__":
    try:
        while True:
            simulate_dyslexia()
            time.sleep(1.0)   # pausa breve entre ciclos
    except KeyboardInterrupt:
        print("\n\033[90m# sesión terminada\033[0m")
