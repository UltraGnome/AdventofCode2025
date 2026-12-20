def instructions(barcode: str) -> int:
    n = len(barcode)
    for k in range(1, n + 1):
        valid = True
        for r in range(k):
            seen = None
            for i in range(r, n, k):
                ch = barcode[i]
                if ch == "?":
                    continue
                if seen is None:
                    seen = ch
                elif ch != seen:
                    valid = False
                    break
            if not valid:
                break
        if valid:
            return k
    return n


class Part1:

    # Take any two points \(A = (x_1, y_1)\) and \(C = (x_2, y_2)\) and treat them as opposite diagonal corners of a square.
    def solution(file_lines: list[str]) -> int:

        result = 0
        for barcode in file_lines:
            result += instructions(barcode)

        return result


class Part2:

    def solution(file_lines: list[str]) -> int:
        result = 0

        return result

with open("test_input.txt", "r") as file:
    f = file.read().splitlines()

print(f"Test input: {Part1.solution(f)}")
# print(f"Part 1: {Part1.solution(trees)}")
# print(f"Part 2: {Part2.solution(trees)}")
