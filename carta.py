class Carta:
    """Representa una carta del mazo de truco (español)"""
    
    # Valores de las cartas en el truco
    VALORES_TRUCO = {
        1: 8,   # As
        2: 9,   # Dos
        3: 10,  # Tres
        4: 1,   # Cuatro
        5: 2,   # Cinco
        6: 3,   # Seis
        7: 4,   # Siete
        10: 5,  # Sota
        11: 6,  # Caballo
        12: 7   # Rey
    }
    
    # Cartas especiales (envido)
    CARTAS_ESPECIALES = {
        (1, 'espadas'): 14,    # As de espadas (más alta)
        (1, 'bastos'): 13,     # As de bastos
        (7, 'espadas'): 12,    # Siete de espadas
        (7, 'oros'): 11        # Siete de oros
    }
    
    def __init__(self, numero, palo):
        self.numero = numero
        self.palo = palo
        
    def valor_truco(self):
        """Devuelve el valor de la carta para el truco"""
        # Primero verificar si es una carta especial
        if (self.numero, self.palo) in self.CARTAS_ESPECIALES:
            return self.CARTAS_ESPECIALES[(self.numero, self.palo)]
        
        # Si no es especial, usar valores normales
        return self.VALORES_TRUCO.get(self.numero, 0)
    
    def valor_envido(self):
        """Devuelve el valor de la carta para el envido"""
        if self.numero in [10, 11, 12]:  # Figuras valen 0
            return 0
        return self.numero
    
    def __str__(self):
        nombres = {1: 'As', 10: 'Sota', 11: 'Caballo', 12: 'Rey'}
        nombre = nombres.get(self.numero, str(self.numero))
        return f"{nombre} de {self.palo}"
    
    def __repr__(self):
        return self.__str__()