import random

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
    def __str__(self):
        return f'{self.suit}{self.rank}'

class Deck:
    def __init__(self):
        self.deck = [Card(s, r) for s in '♣♢♡♠' for r in ('2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A')]

    def shuffle(self):
        if len(self.deck) != 52:
            raise ValueError('Перемешивать можно только полную колоду')
        random.shuffle(self.deck)

    def deal(self):
        if len(self.deck) == 0:
            raise ValueError('Все карты разыграны')
        return self.deck.pop()

    def __str__(self):
        return f'Карт в колоде: {len(self.deck)}'


deck = Deck()

for _ in range(52):
    deck.deal()

try:
    deck.deal()
except ValueError as error:
    print(error)
