import numbers
from itertools import product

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
    items = ("9", "*9", "/2", "1->9", "oct", "bksp")
    # items = {"0->7", "*7", "1->9", "*6", "1", "6", "/3","bksp","oct"}
    for length in range(1, len(items) + 1):
        yield from product(items, repeat=length)

def calculate_instructions(instructions: list[str],limit: bool) -> int:
        result = 0

        unique_results = {0}
        for instruction in instructions:
            for operation in instruction:
                match operation:
                    case m if "*" in m:
                        print(f"{operation}-{m} times {result} : multiply -")
                        old_result = result
                        result = result * int(m.lstrip("*"))
                        if limit and len(str(result)) > 4:
                            result = old_result
                        print(f"result={result} ")
                    case d if "/" in d:
                        print(f"{operation} : divide")
                        old_result = result
                        result = int(result / int(m.lstrip("/")))
                        if limit and len(str(result)) > 4:
                            result = old_result
                        print(f"result={result} ")
                    case s if "-" in s:
                        print(f"{operation} : substitute")
                        old, new = s.split("->")
                        str_result = str(result)
                        result = int(str_result.replace(old, new))
                        print(f"result={result} ")
                    case t if "bksp" in t:
                        print(f"{operation} : truncate_rightmost")
                        str_result = str(result)
                        if len(str_result) <= 1:
                            result = 0
                        else:
                            str_result = str_result[:-1]
                            result = int(str_result)
                    case o if "oct" in o:
                        print(f"{operation} : replace_with_octal_equivalent")
                        oct_result = format(result, "o")
                        old_result = result
                        result = int(oct_result)
                        if limit and len(str(result)) > 4:
                            result = old_result
                        print(f"result={result} ")
                    case _:
                        print(f"{operation} : append")
                        if result == 0:
                            result = int(operation)
                        else:
                            old_result = result
                            str_result = str(result) + operation
                            result = int(str_result)
                            if limit and len(str(result)) > 4:
                                result = old_result
                        print(f"result={result} ")
            unique_results.add(result)
            result = 0
        return sum(unique_results)

class Part1:

    def solution(self) -> int:
        instructions = get_possible_test_button_pushes_3max()

        return calculate_instructions(instructions, False)



class Part2:

    def solution(self) -> int:
        instructions = get_possible_test_button_pushes()
        found = len(instructions)
        print(f"instructions found:{found}")

        return calculate_instructions(instructions, True)

# with open("test_input.txt", "r") as file:
# with open("input.txt", "r") as file:
#     f = file.read().splitlines()

#print(f"Test input: {Part1.solution(f)}")
# print(f"Part 1: {Part1.solution("c")}")
print(f"Part 2: {Part2.solution("c")}")
# print(f"Part 1: {Part1.solution(f)}")
