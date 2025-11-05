from mazo import Mazo
from jugador import Jugador

class JuegoTruco:
    """Clase principal del juego de truco"""
    
    def __init__(self, jugador1_nombre="Jugador 1", jugador2_nombre="Jugador 2"):
        self.mazo = Mazo()
        self.jugador1 = Jugador(jugador1_nombre)
        self.jugador2 = Jugador(jugador2_nombre)
        self.puntos_partida = 15  # Puntos para ganar la partida
        
    def repartir_cartas(self):
        """Reparte 3 cartas a cada jugador"""
        self.mazo.reiniciar()
        
        cartas_j1 = []
        cartas_j2 = []
        
        for _ in range(3):
            cartas_j1.append(self.mazo.repartir_carta())
            cartas_j2.append(self.mazo.repartir_carta())
        
        self.jugador1.recibir_cartas(cartas_j1)
        self.jugador2.recibir_cartas(cartas_j2)
    
    def mostrar_estado(self):
        """Muestra el estado actual del juego"""
        print("\n" + "="*50)
        print("ESTADO DEL JUEGO")
        print("="*50)
        print(f"{self.jugador1}")
        print(f"{self.jugador2}")
        print(f"Puntos para ganar: {self.puntos_partida}")
    
    def jugar_mano(self):
        """Juega una mano completa"""
        print("\n🃏 NUEVA MANO 🃏")
        self.repartir_cartas()
        
        # Mostrar cartas del jugador 1
        self.jugador1.mostrar_mano()
        
        # Verificar envido
        envido_j1 = self.jugador1.calcular_envido()
        envido_j2 = self.jugador2.calcular_envido()
        
        print(f"\nEnvido {self.jugador1.nombre}: {envido_j1}")
        print(f"Envido {self.jugador2.nombre}: {envido_j2}")
        
        if envido_j1 > envido_j2:
            print(f"🎉 {self.jugador1.nombre} gana el envido!")
            self.jugador1.puntos += 2
        elif envido_j2 > envido_j1:
            print(f"🎉 {self.jugador2.nombre} gana el envido!")
            self.jugador2.puntos += 2
        else:
            print("Empate en envido!")
        
        # Jugar las tres bazas
        ganadas_j1 = 0
        ganadas_j2 = 0
        
        for baza in range(3):
            print(f"\n--- BAZA {baza + 1} ---")
            
            # Jugador 1 elige carta
            print("\nTu turno:")
            self.jugador1.mostrar_mano()
            
            while True:
                try:
                    eleccion = int(input("Elige una carta (número): ")) - 1
                    carta_j1 = self.jugador1.jugar_carta(eleccion)
                    if carta_j1:
                        break
                    else:
                        print("Elección inválida. Intenta de nuevo.")
                except (ValueError, IndexError):
                    print("Por favor, ingresa un número válido.")
            
            # Jugador 2 juega (automático - carta aleatoria)
            import random
            carta_j2 = self.jugador2.jugar_carta(random.randint(0, len(self.jugador2.mano) - 1))
            
            print(f"\n{self.jugador1.nombre} jugó: {carta_j1}")
            print(f"{self.jugador2.nombre} jugó: {carta_j2}")
            
            # Determinar ganador de la baza
            if carta_j1.valor_truco() > carta_j2.valor_truco():
                print(f"🏆 {self.jugador1.nombre} gana la baza!")
                ganadas_j1 += 1
            elif carta_j2.valor_truco() > carta_j1.valor_truco():
                print(f"🏆 {self.jugador2.nombre} gana la baza!")
                ganadas_j2 += 1
            else:
                print("Empate en esta baza!")
        
        # Determinar ganador de la mano
        if ganadas_j1 > ganadas_j2:
            print(f"\n🎉 {self.jugador1.nombre} gana la mano!")
            self.jugador1.puntos += 1
        elif ganadas_j2 > ganadas_j1:
            print(f"\n🎉 {self.jugador2.nombre} gana la mano!")
            self.jugador2.puntos += 1
        else:
            print("\nEmpate en la mano!")
    
    def jugar_partida(self):
        """Juega una partida completa"""
        print("🃏 BIENVENIDO AL TRUCO 🃏")
        print(f"Primero en llegar a {self.puntos_partida} puntos gana!")
        
        while self.jugador1.puntos < self.puntos_partida and self.jugador2.puntos < self.puntos_partida:
            self.mostrar_estado()
            input("\nPresiona Enter para jugar la siguiente mano...")
            self.jugar_mano()
        
        # Determinar ganador de la partida
        self.mostrar_estado()
        if self.jugador1.puntos >= self.puntos_partida:
            print(f"\n🏆🎉 ¡{self.jugador1.nombre} GANA LA PARTIDA! 🎉🏆")
        else:
            print(f"\n🏆🎉 ¡{self.jugador2.nombre} GANA LA PARTIDA! 🎉🏆")