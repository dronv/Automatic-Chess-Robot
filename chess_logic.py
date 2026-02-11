import chess
import chess.svg

class ChessLogic:
    def __init__(self):
        self.board = chess.Board()

    def print_board(self):
        print(self.board)
        print("\nWhite to move" if self.board.turn else "\nBlack to move")

    def make_user_move(self, move_uci):
        try:
            move = chess.Move.from_uci(move_uci)

            if move not in self.board.legal_moves:
                print("Illegal move.")
                return None

            self.board.push(move)
            return move

        except:
            print("Invalid move format. Use e2e4 format.")
            return None

    def make_engine_move(self, move):
        self.board.push(move)

    def save_board_svg(self, last_move=None, filename="board.svg"):
        svg = chess.svg.board(self.board, lastmove=last_move)
        with open(filename, "w") as f:
            f.write(svg)

    def is_game_over(self):
        return self.board.is_game_over()
