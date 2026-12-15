from pathlib import Path

# For example, each of these small maps contains one square:
#
# #...#
# .....
# .....
# .....
# #...#
#
# .#..#
# .....
# .....
# .#..#
# .....
#
# .....
# .....
# .##..
# .##..
# .....
#
# #.###
# .##.#
# ##.##
# .#.#.
# .##.#


# These maps each contain two squares:
#
# #..#
# .##.
# .##.
# #..#
#
# #...#
# .....
# ..#.#
# .....
# #.#.#
#
# #...#..
# .......
# ..#...#
# .......
# #...#..
# .......
# ..#...#
#
# .##..
# .##.#
# .....
# #.##.
# ..##.
#
# This map contains 5 squares (four small and one large):
#
# #.#.#
# .....
# #.#.#
# .....
# #.#.#


# me skannataan siis gridiä pisteestä missä on ensimmäinen risuaita. aloita x akselista etene siinä kunnes seuraava risuaita löytyy. Tämä on neliön sivun pituus. Tiedetään neliön yläkulman a ja b, tiedetään sivun pituus.
# Neliön kulmat on siis löydyttävä alempaa y akselilta sivun pituudelta. jos ei löydy, neliötä ei ole ja mennään eteenpäin. seuraava rivi.

# eli muuttujat xcord, ycord, sídeLength, isSquare(boolean), amountofSquares, sizeofgrid, program <- grid jota tutkitaam atm


def findSquare(grid):
    squarecounter = 0
    for indexofrow, row in enumerate(grid):
        for indexofcell, leftupper in enumerate(row):
            ycord = indexofrow
            xcord = indexofcell
            if leftupper == "#":
                print("First corner of a square found! Coordinates: ", ycord, xcord)
                restoftherow = row[xcord + 1 :]

                for rightupperx, rightupper in enumerate(restoftherow):
                    rightupperx += xcord + 1
                    if rightupper == "#":
                        sideLength = rightupperx - xcord
                        print(
                            "Second corner of a square found! Coordinates: ",
                            ycord,
                            rightupperx,
                        )
                        print(
                            "Side length of the square that we found is: ", sideLength
                        )
                        leftbottomY = ycord + sideLength
                        if len(grid) > leftbottomY and (
                            grid[leftbottomY][xcord] == "#"
                            and grid[leftbottomY][xcord + sideLength] == "#"
                        ):
                            print("WE HAVE FOUND A SQUARE JIPII!")
                            squarecounter += 1
    return squarecounter


def show_grid(grid):
    for row in grid:
        print("".join(row))


def readDataIntoGrid():
    path = Path(__file__).parent / "testdata.txt"
    with open(path, "r") as file:
        theGrid = [list(line.strip()) for line in file]
    show_grid(theGrid)
    return theGrid


def main():
    theGrid = readDataIntoGrid()

    print(
        "Number of squares in data is: ",
        findSquare(theGrid),
    )


main()
