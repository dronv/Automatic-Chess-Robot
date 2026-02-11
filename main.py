from chess_logic import ChessLogic
from engine import ChessEngine
from robot import RobotController

STOCKFISH_PATH = "C:\\Users\\dron.vyas\\Documents\\stockfish\\stockfish-windows-x86-64-avx2.exe"

def main():
    game = ChessLogic()
    engine = ChessEngine(STOCKFISH_PATH)
    robot = RobotController()

    while not game.is_game_over():
        game.print_board()
        user_input = input("Your move: ").strip()
        move = game.make_user_move(user_input)

        if move is None:
            continue
        game.save_board_svg(move)

        #engine move
        engine_move = engine.get_best_move(game.board)
        print("Engine plays: ", engine_move)
        robot.move_piece(engine_move)

        game.make_engine_move(engine_move)
        game.save_board_svg(engine_move)
    engine.close()
    print("Game over")

if __name__ == "__main__":
    main()
        