import chess
import time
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
    invalid = 0
    incomplete = 0
    complete = 0
    start = time.time()
    for i, game in enumerate(games):
        result = validateGame(game)
        results[result] += 1
        if result == 0:
            invalid += 1
        elif result == 1:
            incomplete += 1
        else:
            complete += 1
    print("Completed Games: " + str(complete))
    print("Incomplete Games: " + str(incomplete))
    print("Invalid Games: " + str(invalid))
    print("Total:", sum(results.values()))
    print("Time:", round(time.time() - start, 2), "seconds")


if __name__ == "__main__":
    main()