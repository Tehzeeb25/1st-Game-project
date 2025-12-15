import pygame
pygame.init()

game_board = [["", "", ""],
              ["", "", ""],
              ["", "", ""]]

player = "X"
size = 100
screen = pygame.display.set_mode((300, 300))
font = pygame.font.SysFont(None, 80)

def show_game_board(board):
    for row in board:
        print(row)

def check_wining_condition(board, player):
    if board[0][0] == board[0][1] == board[0][2] == player: return True
    if board[1][0] == board[1][1] == board[1][2] == player: return True
    if board[2][0] == board[2][1] == board[2][2] == player: return True
    if board[0][0] == board[1][0] == board[2][0] == player: return True
    if board[0][1] == board[1][1] == board[2][1] == player: return True
    if board[0][2] == board[1][2] == board[2][2] == player: return True
    if board[0][0] == board[1][1] == board[2][2] == player: return True
    if board[0][2] == board[1][1] == board[2][0] == player: return True
    return False

def draw_board():
    screen.fill((255, 255, 255))
    pygame.draw.line(screen, (0,0,0), (100,0), (100,300), 3)
    pygame.draw.line(screen, (0,0,0), (200,0), (200,300), 3)
    pygame.draw.line(screen, (0,0,0), (0,100), (300,100), 3)
    pygame.draw.line(screen, (0,0,0), (0,200), (300,200), 3)

    for r in range(3):
        for c in range(3):
            if game_board[r][c] != "":
                img = font.render(game_board[r][c], True, (0,0,0))
                screen.blit(img, (c*100 + 30, r*100 + 10))

    pygame.display.update()

def play_turn(current_player, move_count):
    draw_board()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            return

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            row, col = y // 100, x // 100
            if game_board[row][col] == "":
                game_board[row][col] = current_player

                if check_wining_condition(game_board, current_player):
                    draw_board()
                    print("Winner:", current_player)
                    pygame.time.wait(1500)
                    pygame.quit()
                    return

                if move_count + 1 == 9:
                    draw_board()
                    print("Draw")
                    pygame.time.wait(1500)
                    pygame.quit()
                    return

                next_player = "O" if current_player == "X" else "X"
                return play_turn(next_player, move_count + 1)

    pygame.time.wait(1500)
    return play_turn(current_player, move_count)

play_turn("X", 0)
