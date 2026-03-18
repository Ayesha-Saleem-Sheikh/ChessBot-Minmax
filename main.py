import chess

from ChessBot import old_pick_move, pick_move, player


def color_name(color: bool) -> str:
    """Return a human-readable side label for a chess color."""
    return "White" if color == chess.WHITE else "Black"


def main():
    board = chess.Board()
    color_choice = input("bComputer Player? (w=white/b=black):").strip().lower()
    if color_choice == 'w':
        computer_color = chess.WHITE
    else:
        computer_color = chess.BLACK
    computer_player = player(computer_color, board)
    human_player = player(not computer_color, board)

    print("Starting FEN position? (hit ENTER for standard starting position):")
    pos = input().strip()
    if pos:
        try:
            board.set_fen(pos)
        except ValueError:
            print("Invalid FEN! Starting from default board.")

    print(board)
    print("------------------------------------------------------------------")

    if computer_player.color == board.turn and not board.is_game_over():
        move = pick_move(board)
        moving_side = color_name(board.turn)
        board.push(move)
        print(f"{moving_side}'s Move: {move}")
        print(board)
        print("FEN Position: ", board.fen())
        print("------------------------------------------------------------------")

    while not board.is_game_over():
        # Uncomment the block below to allow human input instead of the simple bot.
        if human_player.color == chess.WHITE:
            move_input = input()
        else:
            move_input = input()
        move1 = chess.Move.from_uci(move_input)
        moving_side = color_name(board.turn)
        human_player.make_move(board, move1)
   
        # move1 = old_pick_move(board)
        

        print(f"{moving_side}'s Move: {move1}")
        print(board)
        print("FEN Position: ", board.fen())
        print("------------------------------------------------------------------")

        if board.is_game_over():
            break

        move2 = pick_move(board)
        moving_side = color_name(board.turn)
        board.push(move2)
        print(f"{moving_side}'s Move: {move2}")
        print(board)
        print("FEN Position: ", board.fen())
        print("------------------------------------------------------------------")

    print("Game over!")
    result = board.result()
    if result == "1-0":
        print("White wins!")
    elif result == "0-1":
        print("Black wins!")
    else:
        print("Draw!")


if __name__ == "__main__":
    main()
