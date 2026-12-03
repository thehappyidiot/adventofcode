def readNumbers(fileName):
    numbers = []
    with open(fileName, "r") as f:
        for line in f:
            numbers.append(int(line))
    return numbers