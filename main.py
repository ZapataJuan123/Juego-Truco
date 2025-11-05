#!/usr/bin/env python3
"""
Juego de Truco - Archivo principal
Ejecuta este archivo para jugar al truco
"""

from juego import JuegoTruco

def main():
    """Función principal del juego"""
    print("🃏" * 20)
    print("  BIENVENIDO AL TRUCO")
    print("🃏" * 20)
    
    # Pedir nombres de los jugadores
    print("\n¡Configuremos el juego!")
    nombre_j1 = input("Nombre del Jugador 1: ").strip()
    if not nombre_j1:
        nombre_j1 = "Jugador 1"
    
    nombre_j2 = input("Nombre del Jugador 2 (deja vacío para jugar contra la computadora): ").strip()
    if not nombre_j2:
        nombre_j2 = "Computadora"
    
    # Crear y iniciar el juego
    juego = JuegoTruco(nombre_j1, nombre_j2)
    
    try:
        juego.jugar_partida()
    except KeyboardInterrupt:
        print("\n\n👋 ¡Gracias por jugar al truco!")
        print("¡Hasta la próxima!")
    
    # Preguntar si quiere jugar otra partida
    while True:
        respuesta = input("\n¿Quieres jugar otra partida? (s/n): ").lower()
        if respuesta in ['s', 'si', 'sí', 'y', 'yes']:
            # Reiniciar puntos
            juego.jugador1.puntos = 0
            juego.jugador2.puntos = 0
            try:
                juego.jugar_partida()
            except KeyboardInterrupt:
                break
        elif respuesta in ['n', 'no']:
            break
        else:
            print("Por favor, responde 's' para sí o 'n' para no.")
    
    print("\n👋 ¡Gracias por jugar al truco!")
    print("¡Hasta la próxima!")

if __name__ == "__main__":
    main()