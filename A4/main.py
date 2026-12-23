from pathlib import Path


def barcode_reader():
    path = Path(__file__).parent / "testdata.txt"
    with open(path, "r") as file:
        for line in file:
            yield line.strip()  # or just yield line if you want raw lines
