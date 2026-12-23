from pathlib import Path


def barcode_reader():
    path = Path(__file__).parent / "testdata.txt"
    with open(path, "r") as file:
        for line in file:
            yield line.strip()  # or just yield line if you want raw lines


def analyze(barcode):
    firstLetter = None
    letters = []
    length = len(barcode)
    for marker in barcode:
        if marker != "?":
            if firstLetter is None:
                firstLetter = marker

            if marker not in letters:
                letters.append(marker)
        else:
            letters.append("b")
    letterPattern = "".join(letters)
    if letterPattern:
        reconstructed_pattern = (
            letterPattern * ((len(barcode) // len(letterPattern)) + 1)
        )[: len(barcode)]
    else:
        reconstructed_pattern = ""

    print(
        f"Barcode: {barcode}, First letter: {firstLetter}, All letters: {letterPattern}, length: {length}, reconstructed: {reconstructed_pattern}"
    )


def main():
    reader = barcode_reader()
    for barcode in reader:
        analyze(barcode)


main()
