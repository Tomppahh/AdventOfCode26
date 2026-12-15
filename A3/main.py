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

                for rightupperx in range(xcord + 1, len(row)):
                    for rightuppery in range(ycord, len(grid)):
                        if len(grid) <= rightuppery or rightuppery < 0:
                            continue
                        if len(row) <= rightupperx or rightupperx < 0:
                            continue
                        if grid[rightuppery][rightupperx] == "#":
                            print(
                                "Second corner of a square found! Coordinates: ",
                                ycord,
                                rightupperx,
                            )
                            vx = -(rightuppery - ycord)
                            vy = rightupperx - xcord
                            leftbottomY = ycord + vy
                            leftbottomX = xcord + vx
                            rightbottomY = rightuppery + vy
                            rightbottomX = rightupperx + vx
                            if len(grid) <= leftbottomY or leftbottomY < 0:
                                continue
                            if len(grid) <= rightbottomY or rightbottomY < 0:
                                continue
                            if len(row) <= rightbottomX or rightbottomX < 0:
                                continue
                            if len(row) <= leftbottomX or leftbottomX < 0:
                                continue

                            if (
                                grid[leftbottomY][leftbottomX] == "#"
                                and grid[rightbottomY][rightbottomX] == "#"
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
