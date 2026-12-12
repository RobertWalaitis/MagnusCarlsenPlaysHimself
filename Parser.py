import re
import chess.pgn

class normalGame:
    def __init__(self):
        self.magnusColor = 0 # 0 for white 1 for black
        self.moves = ""
    def __str__(self):
        return (str(self.magnusColor) +" "+ self.moves)
    def __repr__(self):
        return (str(self.magnusColor) +" "+ self.moves)

def main():
    chessCoordsToListCoords()

def chessCoordsToListCoords():
    with open("Carlsen_Coords.txt","w") as newFile:
        with open("Carlsen_Moves.txt","r") as file:
            for line in file:
                listOfStuff = line.split(" ")
                color = listOfStuff.pop(0)
                lineToAdd = color + " "
                if color == "1":
                    for move in listOfStuff:
                        coords = ""
                        for indicator in move:
                            match indicator:
                                case "a":
                                    coords += "7"
                                case "b":
                                    coords += "6"
                                case "c":
                                    coords += "5"
                                case "d":
                                    coords += "4"
                                case "e":
                                    coords += "3"
                                case "f":
                                    coords += "2"
                                case "g":
                                    coords += "1"
                                case "h":
                                    coords += "0"
                                case "1":
                                    coords += "7"
                                case "2":
                                    coords += "6"
                                case "3":
                                    coords += "5"
                                case "4":
                                    coords += "4"
                                case "5":
                                    coords += "3"
                                case "6":
                                    coords += "2"
                                case "7":
                                    coords += "1"
                                case "8":
                                    coords += "0"
                        lineToAdd += coords + " "
                else:
                    for move in listOfStuff:
                        coords = ""
                        for indicator in move:
                            match indicator:
                                case "a":
                                    coords += "0"
                                case "b":
                                    coords += "1"
                                case "c":
                                    coords += "2"
                                case "d":
                                    coords += "3"
                                case "e":
                                    coords += "4"
                                case "f":
                                    coords += "5"
                                case "g":
                                    coords += "6"
                                case "h":
                                    coords += "7"
                                case "1":
                                    coords += "0"
                                case "2":
                                    coords += "1"
                                case "3":
                                    coords += "2"
                                case "4":
                                    coords += "3"
                                case "5":
                                    coords += "4"
                                case "6":
                                    coords += "5"
                                case "7":
                                    coords += "6"
                                case "8":
                                    coords += "7"
                        lineToAdd += coords + " "
                newFile.write(lineToAdd + "\n")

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