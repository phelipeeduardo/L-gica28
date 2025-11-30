
import random
import copy

def slide_row_left(row):
    """
    Aplica o comportamento de 'deslizar para a esquerda' e 'combinar' a uma linha do 2048.
    """
    non_zero = [x for x in row if x != 0]

    i = 0
    merged = []
    while i < len(non_zero):
        if i + 1 < len(non_zero) and non_zero[i] == non_zero[i + 1]:
            merged.append(non_zero[i] + non_zero[i + 1])
            i += 2
        else:
            merged.append(non_zero[i])
            i += 1

    return merged + [0] * (4 - len(merged))


def move_left(board):
    """
    Aplica o movimento para a esquerda em todo o tabuleiro 4x4.
    Retorna o novo tabuleiro e se houve movimentação.
    """
    new_board = []
    moved = False

    for row in board:
        new_row = slide_row_left(row)
        if new_row != row:
            moved = True
        new_board.append(new_row)

    return new_board, moved


def add_random_tile(board):
    """
    Adiciona um novo tile (2 ou 4) em uma posição vazia aleatória.
    """
    empty_positions = [(r, c) for r in range(4) for c in range(4) if board[r][c] == 0]

    if not empty_positions:
        return board

    r, c = random.choice(empty_positions)
    board[r][c] = 2 if random.random() < 0.9 else 4
    return board


def turn_move_left(board):
    """
    Executa um turno do 2048 movendo para a esquerda.
    """
    board_copy = copy.deepcopy(board)
    new_board, moved = move_left(board_copy)

    if moved:
        new_board = add_random_tile(new_board)

    return new_board, moved


# ============================
# TESTE
# ============================
if __name__ == "__main__":
    board = [
        [2, 0, 2, 0],
        [0, 0, 0, 0],
        [0, 4, 0, 4],
        [2, 2, 2, 2]
    ]

    print("Tabuleiro antes do movimento:")
    for row in board:
        print(row)

    new_board, moved = turn_move_left(board)

    print("\nTabuleiro depois do movimento para a esquerda:")
    for row in new_board:
        print(row)

    print("\nHouve movimento:", moved)
