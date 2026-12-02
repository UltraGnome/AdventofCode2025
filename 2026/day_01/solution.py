from collections import Counter
import math

class Part1:

    def solution(file_lines: list[str]) -> int:
        result = 0

        top_3 = Counter(int(x) for x in file_lines)
        top_3_values = [val for val, _ in top_3.most_common(3)]

        print(top_3_values)

        result = math.prod(top_3_values)

        return result


class Part2:

    def solution(file_lines: list[str]) -> int:
        result = 0

        bottom_3 = Counter(int(x) for x in file_lines)

        bottom_3_values = [val for val, _ in bottom_3.most_common()[:-3-1:-1]]

        print(bottom_3_values)

        result = math.prod(bottom_3_values)

        return result

#with open("test_input.txt", "r") as file:
with open("input.txt", "r") as file:
    f = file.read().splitlines()

#print(f"Test input: {Part1.solution(f)}")
#print(f"Part 1: {Part1.solution(f)}")
print(f"Part 2: {Part2.solution(f)}")
