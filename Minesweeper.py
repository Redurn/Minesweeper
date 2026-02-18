import random


class Cell:
    def __init__(self, around_mines, mine):
        self.around_mines = around_mines
        self.mine = mine
        self.fl_open = False
        self.marked = False


class GamePole:
    def __init__(self, field_size, number_of_mines):
        self.field_size = field_size
        self.number_of_mines = number_of_mines
        self.lst = []
        self.indx = ((-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1))
        self.pole = [[Cell(0, False) for j in range(self.field_size)] for i in range(self.field_size)]
        self.print_start()

    def init(self):
        count = 0
        while count < self.number_of_mines:
            x = random.randint(0, self.field_size - 1)
            y = random.randint(0, self.field_size - 1)
            if not self.pole[x][y].mine and not self.pole[x][y].fl_open:
                self.pole[x][y].mine = True
                count += 1
        for x in range(self.field_size):
            for y in range(self.field_size):
                for i, j in self.indx:
                    if 0 <= x + i < self.field_size and 0 <= y + j < self.field_size:
                        if self.pole[x+i][y+j].mine:
                            self.pole[x][y].around_mines += 1

    def open_empty_cells(self, x, y):
        self.lst.append(self.pole[x][y])
        for i, j in self.indx:
            if 0 <= x + i < self.field_size and 0 <= y + j < self.field_size:
                self.open(x + i, y + j)
                if (not self.pole[x + i][y + j].around_mines) and (self.pole[x + i][y + j] not in self.lst):
                    self.open_empty_cells(x + i, y + j)

    def open(self, x, y):
        self.pole[x][y].fl_open = True

    def print_start(self):
        print(" ", *range(self.field_size))
        it = iter(range(self.field_size))
        for line in self.pole:
            print(next(it), end=" ")
            for cell in line:
                print("#", end=" ")
            print()

    def start_game(self, X, Y):
        for i in range(-2, 3):
            for j in range(-2, 3):
                if 0 <= X + i < self.field_size and 0 <= Y + j < self.field_size:
                    self.pole[X + i][Y + j].fl_open = True
        self.init()
        self.open_empty_cells(X, Y)

    def show(self):
        print(" ", *range(self.field_size))
        it = iter(range(self.field_size))
        for line in self.pole:
            print(next(it), end=" ")
            for cell in line:
                if not cell.fl_open and not cell.marked:
                    print("#", end=" ")
                elif not cell.fl_open and cell.marked:
                    print("*", end=" ")
                else:
                    print(cell.around_mines, end=" ")
            print()


while True:
    pole_game = GamePole(10, 30)
    x, y = map(int, input("Введите координаты ячейки: ").split())
    pole_game.start_game(x, y)
    game_is_on = True
    while game_is_on:
        pole_game.show()
        action = input("Введите действие: 1 - открыть, 2 - отметить ")
        if action not in ("1", "2"):
            print("Неверное действие")
            continue
        x, y = map(int, input("Введите координаты ячейки: ").split())
        if x >= pole_game.field_size or y >= pole_game.field_size or type(x) != int or type(y) != int:
            print("Неверные координаты")
            continue
        if pole_game.pole[x][y].fl_open:
            print("ячейка уже открыта")
        elif action == "1" and pole_game.pole[x][y].mine:
            print("Игра окончена")
            game_is_on = False
        elif action == "1" and not pole_game.pole[x][y].mine:
            pole_game.open(x, y)
        elif action == "2":
            pole_game.pole[x][y].marked = True
        if not pole_game.pole[x][y].around_mines and not pole_game.pole[x][y].mine:
            pole_game.open_empty_cells(x, y)
    print("Начата новая игра")



