#maze = open("1-93x93.txt", "r")
test = open("1-93x93.txt", "r")
mazeList = []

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
        break

    print(mazeList)
finally:
    test.close()
