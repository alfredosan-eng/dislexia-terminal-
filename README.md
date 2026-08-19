# 🚀 dislexia intentando escribir un comando simple:

[![Ver Aplicación en Vivo](https://img.shields. strata/badge/¡PROBAR_SIMULADOR!-3b82f6?style=for-the-badge&logo=googlechrome&logoColor=white)](https://alfredosan-eng.github.io/dislexia-terminal-/dyslexic_programmer_full_loop.html)

> **Instrucciones:** Haz clic en el botón superior para ejecutar la simulación interactiva en tu navegador.

# dislexia.py

Una simulación de terminal que visualiza la experiencia de un programador con dislexia intentando escribir un comando simple: `echo "Hello World"`.

El script recrea con fidelidad los errores de transposición de letras, la fatiga cognitiva acumulada, y la estrategia de simplificación como mecanismo de resolución — todo corriendo directamente en la terminal, caracter a caracter.

---

## Demo

```
# python3 dislexia.py

  intento 1/4
  frustracion: [████░░░░░░░░░░░░░░░░] 22% — tranquilo

user@terminal:~$ echo "Hello Wrold"
bash: Wrold: command not found

  intento 2/4
  frustracion: [██████████░░░░░░░░░░] 50% — inquieto...

user@terminal:~$ echo "Hello Wolrd"
bash: Wolrd: command not found
[ error de procesamiento: la mente se siente cansada ]

  ...

  solucion
  frustracion: [███░░░░░░░░░░░░░░░░░] 15% — tranquilo

user@terminal:~$ echo "Hi"
Hi
[ funciona. simple. hoy fue suficiente. ]
```

---

## ¿Qué simula?

La dislexia es una diferencia neurológica que afecta la lectura y escritura, especialmente la percepción del orden de las letras. En programación esto se manifiesta como:

- **Transposición de letras** — `World` se convierte en `Wrold`, `Wolrd`, `Wodrl`, `Wrodl`
- **Fatiga cognitiva acumulada** — cada intento fallido cuesta más energía mental
- **Adaptación como solución** — simplificar el objetivo (`Hi` en lugar de `Hello World`) no es rendirse; es una estrategia válida y legítima

El script no busca dramatizar ni victimizar. Busca que quien lo vea, especialmente personas sin dislexia, pueda experimentar aunque sea un fragmento de esa realidad.

---

## Funciones principales

### `typing_effect(text, delay)`
Escribe cada caracter con un pequeño delay aleatorio que imita la escritura humana real, incluyendo micro-variaciones de velocidad.

### `delete_effect(n, delay)`
Borra `n` caracteres hacia atrás uno por uno. El delay aumenta en los intentos finales para reflejar mayor lentitud bajo estrés.

### `show_mood(frustration_pct)`
Muestra una barra ASCII de frustración con colores ANSI. Pasa de verde a amarillo, rojo y magenta conforme los intentos fallan.

### `simulate_dyslexia()`
Orquesta toda la secuencia: 4 intentos con errores de transposición distintos, mensajes de error reales de bash, pausas de agotamiento, y una resolución final simplificada.

---

## Instalación y uso

No requiere dependencias externas. Solo Python 3.

```bash
git clone https://github.com/tu-usuario/dislexia.py
cd dislexia.py
python3 dislexia.py
```

Para detener el loop: `Ctrl + C`

**Compatibilidad:** Linux y macOS. En Windows puede requerir una terminal con soporte ANSI (Windows Terminal o WSL).

---

## Variantes de error simuladas

| Intento | Error     | Tipo de transposición         |
|---------|-----------|-------------------------------|
| 1       | `Wrold`   | o y r invertidas              |
| 2       | `Wolrd`   | l y r invertidas              |
| 3       | `Wodrl`   | múltiple — o, d, r, l         |
| 4       | `Wrodl`   | agrupación distorsionada      |

Estos errores no son aleatorios; están documentados como patrones reales en investigaciones sobre dislexia y escritura en teclado.

---

## Versión interactiva (navegador)

El repositorio incluye `dislexia.html`: la misma simulación corriendo como animación en el navegador sin necesidad de instalar nada, con barra de frustración visual, efectos de shake y loop automático.

Abrirla directamente con cualquier navegador:

```bash
open dislexia.html   # macOS
xdg-open dislexia.html  # Linux
```

---

## Motivación

Este proyecto nació de una conversación sobre cómo hacer visible lo invisible. La dislexia afecta aproximadamente al 10–15% de la población mundial. En entornos técnicos como la programación, donde la precisión en la escritura es constante, el impacto es especialmente significativo — y frecuentemente incomprendido.

La línea final del script lo resume:

```
[ funciona. simple. hoy fue suficiente. ]
```

---

## Licencia

MIT — libre de usar, modificar y compartir.
