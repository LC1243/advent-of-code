############################ Part 1
ids_dict = {}
solution_part1, solution_part2 = 1, 1

with open("input.txt") as file:
    for line in file:
        idx = int(line)
        if idx in ids_dict:
            ids_dict[idx] += 1
        else:
            ids_dict[idx] = 1

sorted_count = {k: v for k, v in sorted(ids_dict.items(), key=lambda item: item[1])}
top_ids = [k for k in list(sorted_count.keys())[-3:]]

for v in top_ids:
    solution_part1 *= v

print(solution_part1)

############################ Part 2

top_ids = [k for k in list(sorted_count.keys())[:3]]
for v in top_ids:
    solution_part2 *= v

print(solution_part2)