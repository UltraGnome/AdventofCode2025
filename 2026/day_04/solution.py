def instructions(barcode: str) -> int:  # Find the shortest repeating pattern length that fits the barcode
    n = len(barcode)
    for k in range(1, n + 1):  # Try each candidate pattern length k, from 1 up to n
        valid = True  # Assume this k works until a conflict is found
        for r in range(k):  # Check each position r (0..k-1) within the repeating pattern
            seen = None  # No character has been seen yet for this pattern position
            for i in range(r, n, k):  # Visit every index that falls on pattern position r (r, r+k, r+2k, ...)
                ch = barcode[i]
                if ch == "?":  # "?" is a wildcard that can match anything
                    continue  # Skip wildcards, they can't cause a conflict
                if seen is None:  # First real character found for this pattern position
                    seen = ch  # Remember it as the expected character
                elif ch != seen:  # A different real character appears at the same pattern position
                    valid = False  # Conflict, so k is not a valid pattern length
                    break  # Stop checking this pattern position
            if not valid:  # A conflict was found at this position
                break  # No need to check the remaining positions for this k
        if valid:  # Every pattern position was consistent for this k
            return k  # k is the smallest valid length, so return it
    return n  # Fallback: the whole barcode is the pattern (k = n always passes, so this is a safeguard)


class Part1:

    def solution(file_lines: list[str]) -> int:

        result = 0
        for barcode in file_lines:
            result += instructions(barcode)

        return result


class Part2:

    def solution(giant_barcode: str) -> int:
        result = 0
        result += instructions(giant_barcode)

        return result

# with open("test_input.txt", "r") as file:
with open("input.txt", "r") as file:
    f = file.read().splitlines()

#print(f"Test input: {Part1.solution(f)}")
# print(f"Part 1: {Part1.solution(f)}")
print(f"Part 2: {Part2.solution("".join(f))}")
# print(f"Part 1: {Part1.solution(f)}")
