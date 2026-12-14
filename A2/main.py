from pathlib import Path

# Red - Orange - Yellow - Green - Blue - Violet
#  0  -   1    -   2    -   3   -  4   -   5
#
#
# PART 2
# # Red - Orange - Yellow - Green - Blue - Violet
#  6  -   1    -   2    -   3   -  4   -   5


def distanceFunc(input1, input2):

    colorRow = "roygbv"
    indexOfInput1 = colorRow.index(input1)
    indexOfInput2 = colorRow.index(input2)
    if indexOfInput2 <= indexOfInput1:
        distance = indexOfInput2 - indexOfInput1 + 6
    else:
        distance = indexOfInput2 - indexOfInput1
    return distance


def iterateTestData():
    sumOfDistances = 0
    path = Path(__file__).parent / "testdata.txt"
    with open(path, "r") as file:
        program = file.readline().strip()
        order = {ch: i for i, ch in enumerate("rvbgyo")}
        program = "".join(
            sorted(program, key=lambda ch: order[ch])
        )  # remove lines 29 and 30 for part 1, this is part 2 stuff
    print(program)
    sumOfDistances += distanceFunc("r", program[0])
    for n in range(len(program) - 1):
        sumOfDistances += distanceFunc(program[n], program[n + 1])
    return sumOfDistances


def main():
    print("Sum is", iterateTestData())


main()


# a on piste 1, b on piste 2. Mittaa etäisyys (b - a) + 1. lisää summaan.
#
#
# esim OBBVB
# Robotti alottaa aina punaselta ohjelman alussa
#
# eli:
# RED -> ORANGE = 1
# ORANGE -> YELLOW -> GREEN -> BLUE = 3
# BLUE -> VIOLET -> RED -> ORANGE -> YELLOW -> GREEN -> BLUE = 6
# BLUE -> VIOLET = 1
# VIOLET -> RED -> ORANGE -> YELLOW -> GREEN -> BLUE = 5
# sum these = 1 + 3 + 6 + 1 + 5 = 16
#
# eli liiku aina oikealle, jos nykypiste = Violet, seuraava piste = Red
# tallenna liikkumisen määrä N, lisää summaan
