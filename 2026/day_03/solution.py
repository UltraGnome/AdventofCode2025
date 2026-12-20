class Part1:

    # Take any two points \(A = (x_1, y_1)\) and \(C = (x_2, y_2)\) and treat them as opposite diagonal corners of a square.
    def solution(trees) -> int:

        result = 0
        point_set = set(trees)
        pts = list(point_set)
        squares = set()

        for i in range(len(pts)):
            x1, y1 = pts[i] # first tree
            for j in range(i + 1, len(pts)): # loop over the rest of the trees
                x2, y2 = pts[j]
                if x1 != x2 and abs(x2 - x1) == abs(y2 - y1):  #  check by finding opposite corners
                    if (x1, y2) in point_set and (x2, y1) in point_set:
                        squares.add(tuple(sorted(((x1, y1), (x1, y2), (x2, y1), (x2, y2)))))

        result = len(squares)
        return result


class Part2:

    def solution(trees) -> int:
        result = 0
        points = set(trees)
        pts = list(points)
        squares = set()

        for i in range(len(pts)):
            x1, y1 = pts[i]
            for j in range(i + 1, len(pts)):
                x2, y2 = pts[j]
                dx, dy = x2 - x1, y2 - y1

                # Both rotated corners land on integer coords only if dx and dy are either both even or both odd (share parity)
                if (dx + dy) % 2 != 0:
                    continue

                bx = (x1 + x2 - dy) // 2
                by = (y1 + y2 + dx) // 2
                dx_pt = (x1 + x2 + dy) // 2
                dy_pt = (y1 + y2 - dx) // 2

                b = (bx, by)
                d = (dx_pt, dy_pt)

                if b in points and d in points:
                    # Sort corners so each square is stored once (not twice for both diagonals)
                    squares.add(tuple(sorted(((x1, y1), b, (x2, y2), d))))

        return len(squares)

# with open("test_input.txt", "r") as file:
with open("input.txt", "r") as file:
    grid = [line.rstrip("\n") for line in file if line.strip()]
    trees = {
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == "#"
    }

# print(f"Test input: {Part1.solution(f)}")
# print(f"Part 1: {Part1.solution(trees)}")
print(f"Part 2: {Part2.solution(trees)}")
