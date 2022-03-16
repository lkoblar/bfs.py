class Location:
    def __init__(self, row, col, dist, path):
        self.row = row
        self.col = col
        self.dist = dist
        self.path = []

# --- Create the maze ---
mazeList = []
def createMaze():
    #test = open("0-0x0.txt", "r")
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
                    mazeList.append(tmp)
                    #print(tmp)
            break
    finally:
        test.close()
        return mazeList        

def find_min_distance(tiles):
    loc = Location(0, 0, 0, [])
    # set the whole grid to unexplored
    explored = [[False for _ in range(len(tiles[0]))] for _ in range(len(tiles))]

    # get the start pos and set it to true
    for row in range(len(tiles)):
        for col in range(len(tiles[row])):
            if tiles[row][col] == "S":
                loc.row = row
                loc.col = col
                explored[row][col] = True
                break
    
    # initialize the queue
    queue = [loc]
    while len(queue) != 0:
        loc = queue.pop(0)
        row, col, dist, path = loc.row, loc.col, loc.dist, loc.path

        # check if reached end
        if tiles[row][col] == "E":
            return dist, path

        # --- checking moves, the letter is for debugging ---
        if is_valid(row - 1, col, tiles, explored):
            queue.append(Location(row - 1, col, dist + 1, path.append("U")))
            explored[row - 1][col] = True


        if is_valid(row + 1, col, tiles, explored):
            queue.append(Location(row + 1, col, dist + 1, path.append("D")))
            explored[row + 1][col] = True


        if is_valid(row, col - 1, tiles, explored):
            queue.append(Location(row, col - 1, dist + 1, path.append("L")))
            explored[row][col - 1] = True


        if is_valid(row, col + 1, tiles, explored):
            queue.append(Location(row, col + 1, dist + 1, path.append("R")))
            explored[row][col + 1] = True

    # return -1 if there is no end / not found
    return -1

# check if the next node is valid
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