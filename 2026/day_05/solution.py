from itertools import product
from collections.abc import Iterable
from queue import Queue
from typing import Tuple, List
import re

def get_possible_test_button_pushes_3max():
    # items = {"9", "*9", "/2", "1->9", "oct", "bksp"}
    items = {"0->7", "*7", "1->9", "*6", "1", "6", "/3","bksp","oct"}

    button_pushes = [
        combo
        for length in range(1, 4)
        for combo in product(items, repeat=length)
    ]

    print((button_pushes))

    return button_pushes

def get_possible_test_button_pushes():
    # items = ("9", "*9", "/2", "1->9", "oct", "bksp")
    items = {"0->7", "*7", "1->9", "*6", "1", "6", "/3","bksp","oct"}
    for length in range(1, len(items) + 1):
        yield from product(items, repeat=length)



def calculate_instructions(instructions: Iterable[list[str]],limit: bool) -> int:
        result = 0

        unique_results = {0}
        for instruction in instructions:
            for operation in instruction:
                match operation:
                    case m if "*" in m:
                        old_result = result
                        result = result * int(m.lstrip("*"))
                        if limit and len(str(result)) > 4:
                            result = old_result
                    case d if "/" in d:
                        old_result = result
                        result = int(result / int(d.lstrip("/")))
                        if limit and len(str(result)) > 4:
                            result = old_result
                    case s if "-" in s:
                        old, new = s.split("->")
                        str_result = str(result)
                        result = int(str_result.replace(old, new))
                    case t if "bksp" in t:
                        str_result = str(result)
                        if len(str_result) <= 1:
                            result = 0
                        else:
                            str_result = str_result[:-1]
                            result = int(str_result)
                    case o if "oct" in o:
                        old_result = result
                        oct_result = format(result, "o")
                        result = int(oct_result)
                        if limit and len(str(result)) > 4:
                            result = old_result
                    case _:
                        if result == 0:
                            result = int(operation)
                        else:
                            old_result = result
                            str_result = str(result) + operation
                            result = int(str_result)
                            if limit and len(str(result)) > 4:
                                result = old_result
            unique_results.add(result)
            result = 0
        return sum(unique_results)

def press_button(time: int, button: str) -> int:
    """
    There are six types of buttons:
    - [A] appends A to the current time
          (if time is 0, replace it instead)
    - [*A] multiplies time by A
    - [/A] divides time by A, rounding down to closest integer
    - [A->B] replaces all occurences of A with B in time
    - [oct] converts time to octal
    - [bksp] deletes last number in time
    """
    match button:
        case button if "*" in button:
            multiplier = int(re.findall(r"\d", button)[0])
            new_time = time * multiplier
            if new_time >= 10000:
                return time
            return new_time
        case button if "/" in button:
            divider = int(re.findall(r"\d", button)[0])
            return time // divider
        case button if "->" in button:
            a, b = re.findall(r"\d", button)
            return int(str(time).replace(a, b))
        case button if "oct" in button:
            new_time = int(oct(time).replace("0o", ""))
            if new_time >= 10000:
                return time
            return new_time
        case button if "bksp" in button:
            new_time = str(time)[:-1]
            if new_time == "":
                return 0
            else:
                return int(new_time)
        case _:
            append = re.findall(r"\d", button)[0]
            new_time = int(f"{time}{append}")
            if new_time >= 10000:
                return time
            return new_time

def find_all_numbers() -> set[int]:
        """
        Given a list of buttons, return a set of all
        times the microwave can end up in, given unlimited
        amount of presses.
        """
        buttons = ["0->7", "*7", "1->9", "*6", "1", "6", "/3","bksp","oct"]

        q: Queue[Tuple[int, str]] = Queue()
        times: set[int] = set({0})
        solved: set[Tuple[int, str]] = set()

        # Add all initial possible button presses
        # starting with a time of 0
        for button in buttons:
            q.put((0, button))

        while not q.empty():
            time_and_button = q.get()
            time, button = time_and_button

            # If a starting time and button to press
            # has already been solved, we don't have
            # to press it again
            if time_and_button in solved:
                continue

            # Press the button and it to solved
            # and its result to times we've seen
            new_time = press_button(time, button)
            solved.add((time, button))
            times.add(new_time)

            # Add all next unsolved button presses
            # to our queue
            for button in buttons:
                time_and_button = (new_time, button)
                if time_and_button in solved:
                    continue
                q.put(time_and_button)

        return times

class Part1:

    def solution(self) -> int:
        instructions = get_possible_test_button_pushes_3max()

        return calculate_instructions(instructions, False)



class Part2:

    def solution(self) -> int:

        return sum(find_all_numbers())

# with open("test_input.txt", "r") as file:
# with open("input.txt", "r") as file:
#     f = file.read().splitlines()

#print(f"Test input: {Part1.solution(f)}")
# print(f"Part 1: {Part1.solution("c")}")
print(f"Part 2: {Part2.solution("c")}")
# print(f"Part 1: {Part1.solution(f)}")
