# 🃏 Juego de Truco en Python

Un juego básico de truco argentino implementado en Python para 2 jugadores.

## 🎮 Cómo jugar

### Reglas básicas del Truco

El truco se juega con cartas españolas (sin 8 y 9), y el objetivo es llegar a **15 puntos** para ganar la partida.

### 🃏 Valor de las cartas (de mayor a menor)

**Cartas especiales:**

1. **As de Espadas** (más alta)
2. **As de Bastos**
3. **Siete de Espadas**
4. **Siete de Oros**

**Cartas normales:** 5. **Tres** (cualquier palo) 6. **Dos** (cualquier palo) 7. **As** de Oros y Copas 8. **Rey** (cualquier palo) 9. **Caballo** (cualquier palo) 10. **Sota** (cualquier palo) 11. **Siete** de Bastos y Copas 12. **Seis** (cualquier palo) 13. **Cinco** (cualquier palo) 14. **Cuatro** (cualquier palo) (más baja)

### 🎯 Cómo se juega una mano

1. **Reparto**: Cada jugador recibe 3 cartas
2. **Envido**: Se calcula automáticamente quien tiene mejor envido (suma de las dos cartas más altas del mismo palo + 20)
3. **Bazas**: Se juegan 3 bazas, ganando quien tenga la carta más alta
4. **Ganador**: Quien gane 2 de las 3 bazas gana la mano

### 🏆 Puntuación

- **Ganar una mano**: 1 punto
- **Ganar el envido**: 2 puntos
- **Objetivo**: Llegar a 15 puntos para ganar la partida

### 🌸 Flor (no implementada aún)

Si tienes las 3 cartas del mismo palo, tienes "flor" y ganas puntos extra.

## 🚀 Cómo ejecutar el juego

1. Asegúrate de tener Python instalado
2. Ejecuta el archivo principal:
   ```bash
   python main.py
   ```

## 📁 Estructura del proyecto

```
juego_truco/
├── main.py          # Archivo principal para ejecutar
├── carta.py         # Clase Carta
├── mazo.py          # Clase Mazo
├── jugador.py       # Clase Jugador
├── juego.py         # Lógica principal del juego
└── README.md        # Este archivo
```

## 🎲 Características implementadas

- ✅ Mazo español completo (sin 8 y 9)
- ✅ Reparto de cartas automático
- ✅ Cálculo automático del envido
- ✅ Sistema de bazas
- ✅ Puntuación automática
- ✅ Detección de ganador
- ✅ Interfaz de consola simple

## 🔮 Mejoras futuras

- [ ] Implementar "truco" y "quiero/no quiero"
- [ ] Agregar flor completa
- [ ] Mejorar la IA del segundo jugador
- [ ] Agregar modo multijugador
- [ ] Interfaz gráfica
- [ ] Sonidos y efectos

## 📚 Aprende más sobre el Truco

El truco es un juego tradicional argentino muy popular. Esta es una versión simplificada para aprender los conceptos básicos.

¡Diviértete jugando! 🎉
