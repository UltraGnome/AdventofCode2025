import re


def longest_diagonal(points):
    # Initialize the maximum distance found so far to 0
    max_dist = 0

    # Initialize variable to store the pair of points with max distance
    # Starts as None (no pair found yet)
    point_pair = None

    # Outer loop: iterate through each point as the first point of a pair
    # We go through all points from index 0 to the second-to-last point
    for i in range(len(points)):

        # Inner loop: iterate through remaining points as the second point
        # Start from i+1 to avoid:
        # - Comparing a point with itself (i == j)
        # - Checking the same pair twice (e.g., (0,1) and (1,0))
        for j in range(i + 1, len(points)):

            # Calculate Euclidean distance between points[i] and points[j]
            # Formula: distance = sqrt((x2-x1)^2 + (y2-y1)^2)
            # points[j][0] is the x-coordinate of point j
            # points[i][0] is the x-coordinate of point i
            dist = ((points[j][0] - points[i][0]) ** 2 +
                    (points[j][1] - points[i][1]) ** 2) ** 0.5

            # If this distance is greater than any we've seen before
            if dist > max_dist:
                # Update the maximum distance
                max_dist = dist

                # Store this pair of points as our current best answer
                point_pair = (points[i], points[j])

    # Return both the maximum distance and the pair of points that created it
    return max_dist, point_pair

def square_area_from_diagonal(coord1, coord2):
        """
        Calculates the area of a square given two opposite corner coordinates.
    
        Args:
            coord1 (tuple): A tuple containing the (x, y) coordinates of the first corner.
            coord2 (tuple): A tuple containing the (x, y) coordinates of the second corner.
    
        Returns:
            iat: The area of the square.
        """
        x1, y1 = coord1
        x2, y2 = coord2
    
        # Calculate the squared length of the diagonal using the distance formula (without the final sqrt)
        # distance^2 = (x2 - x1)^2 + (y2 - y1)^2
        diagonal_squared = (x2 - x1) * (y2 - y1)
    
        # In a square, diagonal^2 = 2 * side^2. So, side^2 (area) = diagonal^2 / 2
        area = int(diagonal_squared) 
    
        return area

class Part1:

    @staticmethod
    def solution(points: list[tuple[int, int]]) -> float:
        diagonal,point_pair = longest_diagonal(points)
        area = int(square_area_from_diagonal(point_pair[0],point_pair[1]))
        return area

class Part2:
    @staticmethod
    def solution(points: list[tuple[int, int]]) -> int:
        result = 0


        return result



# with open("test_input.txt", "r") as file:
with open("input.txt", "r") as file:
    f = file.read().splitlines()
    data = [line.split(',') for line in f]
    ff = [(int(x), int(y)) for x,y in data]

print(f"Part 1: {Part1.solution(ff)}")
# print(f"Part 2: {Part2.solution(f)}")



