class TicTacToe:
    "TicTacToe game"
    def __init__(self):
        self._pole = [[' ' for _ in range(3)] for _ in range(3)]
        self._turn = 0
        self._winner = None

    def mark(self,row,column):
        if  self._winner != None:
            print('Игра окончена')
            return self
        if self._pole[row-1][column-1] == ' ' and self._turn == 0:
            self._pole[row-1][column-1] = 'X'
            self._turn = 1
        elif self._pole[row-1][column-1] == ' ' and self._turn == 1:
            self._pole[row-1][column-1] = 'O'
            self._turn = 0
        else:
            print('Недоступная клетка')
        self._winner = self._check_winner()

    def _check_winner(self):
        lines = list(self._pole)
        lines.extend(zip(*self._pole))
        lines.append([self._pole[i][i] for i in range(3)])
        lines.append([self._pole[i][2 - i] for i in range(3)])

        for player in ("X", "O"):
            if any(all(cell == player for cell in line) for line in lines):
                return player

        if all(cell != " " for row in self._pole for cell in row):
            return "Ничья"

        return None

    def show(self):
        print(f"{'|'.join(self._pole[0])}\n-----\n{'|'.join(self._pole[1])}\n-----\n{'|'.join(self._pole[2])}")

    def winner(self):
        return self._winner
