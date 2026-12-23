from pathlib import Path
from signal import valid_signals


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
    if not letters:
        letterPattern = "b"  # or whatever default you want
    else:
        letterPattern = "".join(letters)
    if letterPattern:
        reconstructed_pattern = (
            letterPattern * ((len(barcode) // len(letterPattern)) + 1)
        )[: len(barcode)]
    else:
        reconstructed_pattern = ""
    # Return all the data you want to print
    return {
        "barcode": barcode,
        "firstLetter": firstLetter,
        "letterPattern": letterPattern,
        "length": length,
        "reconstructed_pattern": reconstructed_pattern,
    }


def minimal_instruction_count(barcode):
    length = len(barcode)
    # Special case: if all characters are '?', any single instruction will do
    if all(marker == "?" for marker in barcode):
        return 1

    # Try every possible pattern length from 1 up to the barcode's length
    for pattern_length in range(1, length + 1):
        # Initialize a pattern of this length with None (unknowns)
        pattern = [None] * pattern_length
        valid_pattern = (
            True  # Assume this pattern length is valid until proven otherwise
        )

        # Go through each character in the barcode
        for i, marker in enumerate(barcode):
            if marker != "?":  # Only care about known letters
                pos = (
                    i % pattern_length
                )  # Find the position in the pattern this letter would map to
                if pattern[pos] is None:
                    # If this pattern position hasn't been set yet, set it to the current letter
                    pattern[pos] = marker
                elif pattern[pos] != marker:
                    # If this pattern position is already set to a different letter, this pattern length is invalid
                    valid_pattern = False
                    break  # No need to check further for this pattern length

        if valid_pattern:
            # If we made it through without conflicts, this is the minimal pattern length needed
            return pattern_length

    # Fallback: if no pattern length worked (should never happen), return the barcode's length
    return length


def main():
    total_instructions = 0
    reader = barcode_reader()
    for barcode in reader:
        analysis = analyze(barcode)
        count = minimal_instruction_count(barcode)
        total_instructions += count
        print(
            f"Barcode: {analysis['barcode']}, First letter: {analysis['firstLetter']}, "
            f"All letters: {analysis['letterPattern']}, length: {analysis['length']}, "
            f"reconstructed: {analysis['reconstructed_pattern']}, minimal instructions: {count}"
        )
    print(f"Total minimal instructions: {total_instructions}")


main()
