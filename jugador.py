class Jugador:
    """Representa un jugador de truco"""
    
    def __init__(self, nombre):
        self.nombre = nombre
        self.mano = []
        self.puntos = 0
        
    def recibir_cartas(self, cartas):
        """Recibe cartas para la mano"""
        self.mano = cartas
    
    def jugar_carta(self, indice):
        """Juega una carta de la mano"""
        if 0 <= indice < len(self.mano):
            return self.mano.pop(indice)
        return None
    
    def mostrar_mano(self):
        """Muestra las cartas en la mano"""
        print(f"\nMano de {self.nombre}:")
        for i, carta in enumerate(self.mano):
            print(f"{i + 1}. {carta}")
    
    def calcular_envido(self):
        """Calcula el valor del envido en la mano"""
        cartas_por_palo = {}
        
        # Agrupar cartas por palo
        for carta in self.mano:
            if carta.palo not in cartas_por_palo:
                cartas_por_palo[carta.palo] = []
            cartas_por_palo[carta.palo].append(carta)
        
        max_envido = 0
        
        # Calcular envido para cada palo
        for palo, cartas in cartas_por_palo.items():
            if len(cartas) >= 2:
                # Tomar las dos cartas más altas del palo
                valores = sorted([carta.valor_envido() for carta in cartas], reverse=True)
                envido_palo = 20 + valores[0] + valores[1]
                max_envido = max(max_envido, envido_palo)
            else:
                # Solo una carta de este palo
                max_envido = max(max_envido, cartas[0].valor_envido())
        
        return max_envido
    
    def tiene_flor(self):
        """Verifica si el jugador tiene flor (3 cartas del mismo palo)"""
        if len(self.mano) != 3:
            return False
            
        palo_primera = self.mano[0].palo
        return all(carta.palo == palo_primera for carta in self.mano)
    
    def __str__(self):
        return f"{self.nombre} (Puntos: {self.puntos})"