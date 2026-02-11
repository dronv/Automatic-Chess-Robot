import chess

class RobotController:

    def move_piece(self, move):
        from_sq = chess.square_name(move.from_square)
        to_sq = chess.square_name(move.to_square)

        print(f"Robot moving piece from {from_sq} to {to_sq}")
