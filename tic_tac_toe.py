"""Классическая игра "крестики - нолики".

Используемые функции:
    draw_field - Выводит в консоль игровое поле 3 на 3 со значениями ячеек.
    make_move - Обрабатывает ход игрока.
    check_win - Проверяет наличие победной комбинации.
    go_game - Основная функция игры в крестики-нолики.
        Управляет игровым процессом: отображает поле, обрабатывает ходы,
        проверяет победу и объявляет победителя.
"""

FIELD = [1, 2, 3, 4, 5, 6, 7, 8, 9]


def draw_field():
    """Выводит в консоль игровое поле 3 на 3 со значениями ячеек."""
    print('-------------------')
    print('|  ' + str(FIELD[0]) +
          '  |  ' + str(FIELD[1]) +
          '  |  ' + str(FIELD[2]) + '  |')
    print('-------------------')
    print('|  ' + str(FIELD[3]) +
          '  |  ' + str(FIELD[4]) +
          '  |  ' + str(FIELD[5]) + '  |')
    print('-------------------')
    print('|  ' + str(FIELD[6]) +
          '  |  ' + str(FIELD[7]) +
          '  |  ' + str(FIELD[8]) + '  |')
    print('-------------------')


def make_move(player):
    """Обрабатывает ход игрока."""
    index = input(f'Игрок {player}, твой ход! Выбери ячейку: ')
    while not index.isdigit() or int(index) not in FIELD:
        index = input('Будь зайкой, введи номер ячейки: ')
    print('Твой ход принят.')
    FIELD[int(index)-1] = player


def check_win(field):
    """Проверяет наличие победной комбинации."""
    win_coord = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
                 (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))

    for coord in win_coord:
        if FIELD[coord[0]] == FIELD[coord[1]] == FIELD[coord[2]]:
            return True
    return False


def go_game():
    """
    Основная функция игры в крестики-нолики.

    Управляет игровым процессом: отображает поле, обрабатывает ходы,
    проверяет победу и объявляет победителя.
    """
    move = 0
    player = 'X'
    while not check_win(FIELD):
        player = 'O' if move % 2 != 0 else 'X'
        draw_field()
        make_move(player)
        move += 1
    print(f'Победил игрок {player}!')


go_game()
