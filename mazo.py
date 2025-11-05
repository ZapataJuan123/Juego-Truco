import random
from carta import Carta

class Mazo:
    """Mazo de cartas españolas para el truco"""
    
    def __init__(self):
        self.cartas = []
        self.crear_mazo()
        
    def crear_mazo(self):
        """Crea un mazo español sin 8 y 9"""
        palos = ['espadas', 'bastos', 'oros', 'copas']
        numeros = [1, 2, 3, 4, 5, 6, 7, 10, 11, 12]  # Sin 8 y 9
        
        for palo in palos:
            for numero in numeros:
                self.cartas.append(Carta(numero, palo))
    
    def mezclar(self):
        """Mezcla las cartas del mazo"""
        random.shuffle(self.cartas)
    
    def repartir_carta(self):
        """Reparte una carta del mazo"""
        if self.cartas:
            return self.cartas.pop()
        return None
    
    def cartas_restantes(self):
        """Devuelve la cantidad de cartas restantes"""
        return len(self.cartas)
    
    def reiniciar(self):
        """Reinicia el mazo completo"""
        self.cartas.clear()
        self.crear_mazo()
        self.mezclar()