#from parser import parseDataFromPGN, chessCoordsToListCoords
def main():
    #take carlsen moves
    #make all combinations of players
    whitePlayers = {}
    blackPlayers = {}
    with open("Carlsen_Coords.txt", "r") as file:
        counter = 0
        for line in file:
            line = line.strip().split(" ")
            if line[0] == "0":
                whitePlayers[counter] = line[1:]
            else:
                blackPlayers[counter] = line[1:]
            counter += 1
    gameKeys = []
    for p1 in whitePlayers.keys():
        for p2 in blackPlayers.keys():
            for p3 in whitePlayers.keys():
                for p4 in blackPlayers.keys():
                    if p1 == p3 or p2 == p4:
                        pass
                    else:
                        gameKeys.append([p1,p2,p3,p4])
                    print(f"{p1} {p2} {p3} {p4}")
    print(gameKeys)
    #set the moves up to be sent
    #set up results collector

if __name__ == "__main__":
    main()