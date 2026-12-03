############################ Part 1
tree_positions = []
N = 0

with open("input.txt") as file:
    for i, line in enumerate(file):
        line = line.strip()
        N += 1
        for j, pos in enumerate(line):
            if pos == "#":
                tree_positions.append((i, j))


def build_squares_part1():
    num_squares = 0
    for i, tree in enumerate(tree_positions):
        x, y = tree
        for j in range(i + 1, len(tree_positions)):
            # same row
            if tree_positions[j][0] == x:
                x_dist = tree_positions[j][1] - y
                if x + x_dist < N and (x + x_dist, y) in tree_positions and (x + x_dist, y + x_dist) in tree_positions:
                        num_squares += 1

    return num_squares


############################ Part 2
def build_squares_part2():
    """Since we search with every pair up and down each square is counted 4 times."""
    num_squares = 0
    trees = set(tree_positions)
    for i, tree in enumerate(tree_positions):
        for j in range(i + 1, len(tree_positions)):
            x_a, y_a = tree
            x_b, y_b = tree_positions[j]

            dx = x_b - x_a
            dy = y_b - y_a

            # rotating vector 90 degrees (find other corners)
            rotation_1, rotation_2 = (-dy, dx), (dy, -dx) 

            for r in (rotation_1, rotation_2):
                C = (x_a + r[0], y_a + r[1])
                D = (x_b + r[0], y_b + r[1])
                if C in trees and D in trees:
                    num_squares += 1
                    
    return num_squares // 4

print(build_squares_part1())
print(build_squares_part2())
