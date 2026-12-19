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
def parseDataFromPGN(fileTo, fileFrom, names):
    with open(fileTo,"w") as newFile:
        with open(fileFrom, encoding = "utf-8") as file:

            while True:
                game = chess.pgn.read_game(file)
                if game == None:
                    break
                playerColor = 0 if (game.headers["White"] in names) else 1
                moves = " ".join(move.uci() for move in game.mainline_moves())
                toPrint = str(playerColor)
                counter = 1
                if playerColor:#if black
                    counter = 0
                for move in moves.split(" "):
                    counter += 1
                    if counter == 2:
                        toPrint += " "+move
                        counter = 0
                newFile.write(toPrint + "\n")
def main():
    toFile = "Carlsen_Moves.txt"
    fromFile = "Carlsen.pgn"
    acceptableNames = ["Carlsen,M", "Carlsen,Magnus"]
    parseDataFromPGN(toFile, fromFile, acceptableNames)
    whiteMovesets = []
    blackMovesets = []
    with open(toFile, "r") as file:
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
            game.headers["Event"] = acceptableNames[0] + " Vs. " + acceptableNames[0]
            game.headers["Result"] = board.result()
            game.headers["Site"] = "None"
            game.headers["Date"] = "None"
            game.headers["Round"] = "None"
            game.headers["White"] = acceptableNames[0]
            game.headers["Black"] = acceptableNames[0]
            exporter = chess.pgn.StringExporter(headers=True,variations=False,comments=False)
            pgn.write(game.accept(exporter))
            pgn.write("\n\n")


if __name__ == "__main__":
    main()