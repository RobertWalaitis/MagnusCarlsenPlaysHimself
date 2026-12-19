import chess
import chess.pgn
from collections import Counter
board = chess.Board()
def validateGame(moves):# 0 = error:1 = incomplete:2 = complete
    board.reset()
    try:
        for uci in moves:
            move = chess.Move.from_uci(uci)
            if move not in board.legal_moves:
                return 0
            board.push(move)
            if board.is_game_over():
                return 2
        return 1
    except(ValueError, TypeError):
        return 0
def main():
    whiteMovesets = []
    blackMovesets = []
    with open("Carlsen_Moves.txt", "r") as file:
        for line in file:
            moves = line.strip().split(" ")[1:]
            if line[0] == "0": #if white
                whiteMovesets.append(moves)
            else:
                blackMovesets.append(moves)
    games = []
    for whiteMoveset in whiteMovesets:
        for blackMoveset in blackMovesets:
            game = []
            for i in range(len(whiteMoveset) if len(whiteMoveset) <= len(blackMoveset) else len(blackMoveset)):
                game.append(whiteMoveset[i])
                game.append(blackMoveset[i])
            games.append(game)
    results = Counter()
    completeGames = []
    for i, game in enumerate(games):
        result = validateGame(game)
        results[result] += 1
        if result == 2:
            completeGames.append(game)
    with open("completeGames.pgn", "w", encoding="utf-8") as pgn:
        for moves in completeGames:
            game = chess.pgn.Game()
            board.reset()
            node = game
            for uci in moves:
                move = chess.Move.from_uci(uci)
                node = node.add_variation(move)
                board.push(move)
                if board.is_game_over():
                    break
            game.headers["Event"] = "Magnus Vs. Magnus"
            game.headers["Result"] = board.result()
            game.headers["Site"] = "None"
            game.headers["Date"] = "None"
            game.headers["Round"] = "None"
            game.headers["White"] = "Magnus C."
            game.headers["Black"] = "Magnus C."
            exporter = chess.pgn.StringExporter(headers=True,variations=False,comments=False)
            pgn.write(game.accept(exporter))
            pgn.write("\n\n")


if __name__ == "__main__":
    main()