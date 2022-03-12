import queue


def createMaze():
    maze = []
    maze.append(["#","#", "#", "#", "#", "O", "#", "#", "#"])
    maze.append(["#"," ", " ", " ", " ", " ", " ", " ", "#"])
    maze.append(["#"," ", "#", "#", " ", "#", "#", " ", "#"])
    maze.append(["#"," ", "#", " ", " ", " ", "#", " ", "#"])
    maze.append(["#"," ", "#", " ", "#", " ", "#", " ", "#"])
    maze.append(["#"," ", "#", " ", "#", " ", "#", " ", "#"])
    maze.append(["#"," ", "#", " ", "#", " ", "#", "#", "#"])
    maze.append(["#"," ", " ", " ", " ", " ", " ", " ", "#"])
    maze.append(["#","#", "#", "#", "#", "#", "#", "X", "#"])

    return maze


def printMaze(maze, path=""):
    for x, pos in enumerate(maze[0]):
        if pos == "O":
            start = x

    axisX = start
    axisY = 0
    pos = set()
    for move in path:
        if move == "L":
            axisX -= 1
        elif move == "R":
            axisX += 1
        elif move == "U":
            axisY -= 1
        elif move == "D":
            axisY += 1

        pos.add((axisY, axisX ))
    
    for axisY, row in enumerate(maze):
        for axisX , col in enumerate(row):
            if (axisY, axisX ) in pos:
                print("+ ", end="")
            else:
                print(col + " ", end="")
        print()
        


def valid(maze, moves):
    for x, pos in enumerate(maze[0]):
        if pos == "O":
            start = x

    axisX = start
    axisY = 0
    for move in moves:
        if move == "L":
            axisX -= 1
        elif move == "R":
            axisX += 1
        elif move == "U":
            axisY -= 1
        elif move == "D":
            axisY += 1
        if not(0 <= axisX < len(maze[0]) and 0 <= axisY < len(maze)):
            return False
        elif (maze[axisY][axisX ] == "#"):
            return False

    return True

def findEnd(maze, moves):
    for x, pos in enumerate(maze[0]):
        if pos == "O":
            start = x

    axisX = start
    axisY = 0
    for move in moves:
        if move == "L":
            axisX -= 1
        elif move == "R":
            axisX += 1
        elif move == "U":
            axisY -= 1
        elif move == "D":
            axisY += 1

    if maze[axisY][axisX ] == "X":
        print("Found: " + moves)
        printMaze(maze, moves)
        return True

    return False


# MAIN ALGORITHM

nums = queue.Queue()
nums.put("")
add = ""
maze  = createMaze()

while not findEnd(maze, add): 
    add = nums.get()
    #print(add)
    for axisY in ["L", "R", "U", "D"]:
        put = add + axisY
        if valid(maze, put):
            nums.put(put)