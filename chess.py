a_row = ["♖", "♘", "♗", "♔", "♕", "♗", "♘", "♖"]
b_row = ["♙", "♙", "♙", "♙", "♙", "♙", "♙", "♙"]
empty_row = ["  "] * 6
g_row = ["♟", "♟", "♟", "♟", "♟", "♟", "♟", "♟"]
h_row = ["♜", "♞", "♝", "♛", "♚", "♝", "♞", "♜"]

board = f'{a_row}\n{b_row}\n{empty_row[0]}\n{empty_row[1]}\n{empty_row[2]}\n{empty_row[3]}\n{g_row}\n{h_row}'
print(board)