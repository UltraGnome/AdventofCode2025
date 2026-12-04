from collections import Counter
import math
from enum import Enum

class Waypoint(Enum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5


class Waypoint2(Enum):
    r = 6
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5

class Part1:


    def solution(file_lines: list[str]) -> int:
        result = 0
        current = "r"

        waypoints = 6
        index = 0

        for instruction in file_lines:
            for step in instruction:
                print(step)
                index += 1
                steps = (Waypoint[step].value - Waypoint[current].value)
                current = step
                if steps <= 0:
                    # the robot never stands still and if negative we have moved to the next loop
                    steps = steps + waypoints

                result += steps

        return result


class Part2:

    def solution(file_lines: list[str]) -> int:
        result = 0
        current = "r"

        waypoints = 6
        index = 0
        for instruction in file_lines:
            instruction_list = list(instruction)
            print(instruction_list)
            sorted_instruction_list = sorted(instruction_list, key=lambda item: Waypoint2[item].value, reverse=True)
            print(sorted_instruction_list)

            for step in sorted_instruction_list:
                print(step)
                index += 1
                steps = (Waypoint[step].value - Waypoint[current].value)
                current = step
                if steps <= 0:
                    # the robot never stands still and if negative we have moved to the next loop
                    steps = steps + waypoints

                result += steps

        return result

# with open("test_input.txt", "r") as file:
with open("input.txt", "r") as file:
    f = file.read().splitlines()

# print(f"Test input: {Part1.solution(f)}")
# print(f"Part 1: {Part1.solution(f)}")
print(f"Part 2: {Part2.solution(f)}")
