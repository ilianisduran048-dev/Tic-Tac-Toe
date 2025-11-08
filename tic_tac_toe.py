from random import randrange

# Función para mostrar el tablero
def display_board(board):
    print("+-------+-------+-------+")
    for row in range(3):
        print("|       |       |       |")
        print(f"|   {board[row][0]}   |   {board[row][1]}   |   {board[row][2]}   |")
        print("|       |       |       |")
        print("+-------+-------+-------+")

# Función para verificar si alguien ganó
def victory_for(board, sign):
    # Filas
    for row in board:
        if all(cell == sign for cell in row):
            return True
    # Columnas
    for col in range(3):
        if all(board[row][col] == sign for row in range(3)):
            return True
    # Diagonales
    if all(board[i][i] == sign for i in range(3)) or all(board[i][2 - i] == sign for i in range(3)):
        return True
    return False

# Función para movimiento del usuario
def enter_move(board):
    while True:
        move = input("Ingresa tu movimiento: ")
        if not move.isdigit():
            print("❌ Ingresa un número válido.")
            continue
        move = int(move)
        if move < 1 or move > 9:
            print("❌ Movimiento fuera de rango. (1-9)")
            continue

        # Convertir número a fila y columna
        row = (move - 1) // 3
        col = (move - 1) % 3

        if board[row][col] in ['X', 'O']:
            print("❌ Cuadro ocupado. Intenta otro.")
        else:
            board[row][col] = 'O'
            break

# Función para movimiento de la máquina (aleatorio)
def draw_move(board):
    free = []
    for row in range(3):
        for col in range(3):
            if board[row][col] not in ['X', 'O']:
                free.append((row, col))
    if free:
        move = free[randrange(len(free))]
        board[move[0]][move[1]] = 'X'

# Función para revisar si hay espacios libres
def make_list_of_free_fields(board):
    return [(r, c) for r in range(3) for c in range(3) if board[r][c] not in ['X', 'O']]

# ---- PROGRAMA PRINCIPAL ----
board = [[1, 2, 3],
         [4, 'X', 6],
         [7, 8, 9]]

display_board(board)

while True:
    # Movimiento del usuario
    enter_move(board)
    display_board(board)

    if victory_for(board, 'O'):
        print("🎉 ¡Has ganado!")
        break

    if not make_list_of_free_fields(board):
        print("🤝 ¡Empate!")
        break

    # Movimiento de la máquina
    draw_move(board)
    display_board(board)

    if victory_for(board, 'X'):
        print("💻 La máquina ha ganado.")
        break

    if not make_list_of_free_fields(board):
        print("🤝 ¡Empate!")
        break

