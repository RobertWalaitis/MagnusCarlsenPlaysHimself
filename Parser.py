import chess.pgn
def main():
    parseDataFromPGN()

def parseDataFromPGN():
    with open("Carlsen_Moves.txt","w") as newFile:
        with open("Carlsen.pgn", encoding = "utf-8") as file:

            while True:
                game = chess.pgn.read_game(file)
                if game == None:
                    break
                magCol = 0 if ((game.headers["White"] == "Carlsen,M") or (game.headers["White"] == "Carlsen,Magnus")) else 1
                moves = " ".join(move.uci() for move in game.mainline_moves())
                toPrint = str(magCol)
                counter = 1
                if magCol:#if black
                    counter = 0
                for move in moves.split(" "):
                    counter += 1
                    if counter == 2:
                        toPrint += " "+move
                        counter = 0
                newFile.write(toPrint + "\n")

if __name__ == "__main__":
    main()