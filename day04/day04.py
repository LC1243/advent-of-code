############################ Part 1
with open("input.txt") as file:
    lines = file.read().strip().splitlines()

def is_valid(code, k):
    instructions = [None] * k
    for i in range(len(code)):
        if code[i] == "?":
            continue

        if instructions[i % k] is None:
            instructions[i % k] = code[i]
        elif instructions[i % k] != code[i]:
            return False

    return True

def barcode_instructions(lines):
    instructions = 0
    for code in lines:
        for k in range(1, len(code) + 1):
            if is_valid(code, k):
                instructions += k
                break

    return instructions


############################ Part 2
def joint_code_instructions(lines):
    joint_code = "".join(lines)
    for k in range(1, len(joint_code) + 1):
        if is_valid(joint_code, k):
            return k


print(barcode_instructions(lines))
print(joint_code_instructions(lines))