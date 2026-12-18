#from parser import parseDataFromPGN, chessCoordsToListCoords
import json
class chessNode():
    def __init__(self,value):
        self.value = value
        self.children = []
    def addChild(self,child):
        self.children.append(child)
    def printTree(self, level=0):
        print("  " * level + str(self.value))
        for child in self.children:
            child.printTree(level + 1)

def addMovesToTree(rootNode,moves):
    head = rootNode
    for move in moves:
        for child in head.children:
            if child.value == move:
                head = child
                break
        else:
            newNode = chessNode(move)
            head.addChild(newNode)
            head = newNode

def treeToDict(node):
    return {"value" : node.value, "children" : [treeToDict(child) for child in node.children]}

def dictToTree(data):
    node = chessNode(data["value"])
    for child in data["children"]:
        node.addChild(dictToTree(child))
    return node

def readTree(filename):
    with open(filename, "r") as file:
        data = json.load(file)
    root = dictToTree(data)
    return root

def makeRootTrees():
    blackRoot = chessNode("root")
    whiteRoot = chessNode("root")
    with open("Carlsen_Coords.txt", "r") as file:
        for line in file:
            line = line.strip().split(" ")
            if line[0] == "0":
                addMovesToTree(whiteRoot, line[1:])
            else:
                addMovesToTree(blackRoot, line[1:])
    with open("blackTree.json", "w") as file:
        json.dump(treeToDict(blackRoot), file, indent = 1)
    with open("whiteTree.json", "w") as file:
        json.dump(treeToDict(whiteRoot), file, indent = 1)

def countLeaves(node):
    if len(node.children) == 0:
        return 1
    return sum(countLeaves(child) for child in node.children)
def main():
    #take carlsen moves
    #make move tree for both colors
    #set up results collector
    blackRoot = readTree("blackTree.json")
    blackLeaves = countLeaves(blackRoot)
    print(blackLeaves)
    


if __name__ == "__main__":
    main()