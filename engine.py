import chess.engine

class ChessEngine:
    def __init__(self, stockfish_path):
        self.engine = chess.engine.SimpleEngine.popen_uci(stockfish_path)

    def get_best_move(self, board, think_time=0.5):
        result = self.engine.play(board, chess.engine.Limit(time=think_time))
        return result.move

    def close(self):
        self.engine.quit()
