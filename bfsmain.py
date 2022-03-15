class Location:
    def __init__(self, row, col, dist, path):
        self.row = row
        self.col = col
        self.dist = dist
        self.path = path

mazeList = []
def createMaze():
    test = open("1-93x93.txt", "r")
    try:
        while True:
            for line in test:
                for word in line.split():
                    tmp = []
                    for char in word:
                        if char == "\n":
                            break
                        if char == " ":
                            break
                        else:
                            tmp.append(char)
                            #print(tmp)
                    mazeList.append(tmp)
                    print(tmp)
            break
    finally:
        test.close()
        return mazeList        

def find_min_distance(tiles):
    loc = Location(0, 0, 0, "")
    explored = [[False for _ in range(len(tiles[0]))] for _ in range(len(tiles))]

    for row in range(len(tiles)):
        for col in range(len(tiles[row])):
            if tiles[row][col] == "S":
                loc.row = row
                loc.col = col
                explored[row][col] = True
                break
    
    queue = [loc]
    while len(queue) != 0:
        loc = queue.pop(0)
        row, col, dist, path = loc.row, loc.col, loc.dist, loc.path

        if tiles[row][col] == "E":
        
            return dist, path

        if is_valid(row - 1, col, tiles, explored):
            queue.append(Location(row - 1, col, dist + 1, "U"))
            explored[row - 1][col] = True

            #print("U", end =",")

        if is_valid(row + 1, col, tiles, explored):
            queue.append(Location(row + 1, col, dist + 1, "D"))
            explored[row + 1][col] = True

            #print("D", end =",")

        if is_valid(row, col - 1, tiles, explored):
            queue.append(Location(row, col - 1, dist + 1, "L"))
            explored[row][col - 1] = True

            #print("L", end =",")

        if is_valid(row, col + 1, tiles, explored):
            queue.append(Location(row, col + 1, dist + 1, "R"))
            explored[row][col + 1] = True

            #print("R", end =",")


    return -1

def is_valid(row, col, tiles, explored):
    if ((row >= 0 and col >= 0) and
        (row < len(tiles) and col < len(tiles[0])) and
        tiles[row][col] != "#" and
        not explored[row][col]):
        return True
    return False

if __name__ == '__main__':
    createMaze()
    print(find_min_distance(mazeList))