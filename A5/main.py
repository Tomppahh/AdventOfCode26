from operator import contains
import pathlib

def readDatafromFile(file):
    path = pathlib.Path(__file__).parent / file
    with open(path, "r") as f:
        data = f.read()
        return data
def buttons(data):
    displayedValue = 0
    buttons = re.findall(r"\[([^\]]+)\]", data)
    for button in buttons:
        if button.isdigit():
            displayedValue += button
        elif button.startswith("*"):
               factor = int(button[1:])
               displayed_value = str(int(displayed_value) * factor)
        elif contains(button, "->")
    return displayedValue

def main():
    filename = "testdata.txt"
    data = readDatafromFile(filename)
    print(data)


main()
