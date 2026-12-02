############################ Part 1
pattern = ["r", "o", "y", "g", "b", "v"]
distance_matrix = dict()
for i in pattern:
    row = dict()
    for j in pattern:
        if pattern.index(i) < pattern.index(j):
            row[j] = pattern.index(j) - pattern.index(i)
        elif pattern.index(i) > pattern.index(j):
            row[j] = 6 - (pattern.index(i) - pattern.index(j))
        else:
            row[j] = 6

    distance_matrix[i] = row

def total_distance(program, start_point="r"):
    total_distance = 0
    for p in program:
        total_distance += distance_matrix[start_point][p]
        start_point = p
    return total_distance


############################ Part 2
from collections import Counter

def maximize_distances(program, start_point='r'):
    maximized_program = ""
    remaining = Counter(program)


    while remaining:
        best_choice = max(remaining, key=lambda color: distance_matrix[start_point][color])
        maximized_program += best_choice
        
        remaining[best_choice] -= 1
        if remaining[best_choice] == 0:
            del remaining[best_choice]

        start_point = best_choice

    return maximized_program

with open("input.txt") as file:
    file_content = file.read().strip()

print(total_distance(file_content))
print(total_distance(maximize_distances(file_content)))
