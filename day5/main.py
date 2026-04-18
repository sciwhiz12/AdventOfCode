import re

with open('input.txt') as fileInput:
    inputLines = fileInput.readlines()

# First, find the blank line which separate instructions from the current stacks
blankLine = 0
for line in inputLines:
    if len(line.rstrip()) == 0:
        break
    blankLine += 1

# Then, working backwards, parse the line of stack numbers and find out their string indices
# Assume that stack numbers are a single digit only (otherwise this would be more difficult)

# This is the list of stacks
# List index 0 is stack 1 (see below)
stacks = []

# This contains the string indices for each stack
# List index 0 is stack 1, containing the string index for that stack, and so forth
stackStrIndices = []

stackNumbersLine = inputLines[blankLine - 1]
for chIdx in range(0, len(stackNumbersLine)):
    if str.isdigit(stackNumbersLine[chIdx]):
        stackStrIndices.append(chIdx)
        stacks.append([])  # Prepare blank stack

# Use those indices to query within the stack content lines
for lineIdx in range(blankLine - 2, -1, -1):  # Work backwards
    line = inputLines[lineIdx].rstrip()
    for stackIdx in range(0, len(stacks)):
        stackStrIdx = stackStrIndices[stackIdx]
        if len(line) <= stackStrIdx:
            break  # Index passes line length, so this (and all onwards) are not in the line
        ch = line[stackStrIdx]
        if not ch.isspace():
            stacks[stackIdx].append(ch)

# Work through each instruction line
regex = re.compile(r'move (\d+) from (\d+) to (\d+)')
instructions = []

for lineIdx in range(blankLine + 1, len(inputLines)):
    line = inputLines[lineIdx].rstrip()
    match = regex.match(line)

    count = int(match.group(1))
    # Lists are 0-indexed, while instructions are 1-indexed
    sourceIdx = int(match.group(2)) - 1
    destIdx = int(match.group(3)) - 1

    instructions.append((count, sourceIdx, destIdx))


# Part 1
part1Stacks = []
for stack in stacks:
    part1Stacks.append(stack[:])

for inst in instructions:
    count = inst[0]
    sourceIdx = inst[1]
    destIdx = inst[2]
    for _ in range(0, count):
        part1Stacks[destIdx].append(part1Stacks[sourceIdx].pop())

top = ""
for stack in part1Stacks:
    top += stack[len(stack) - 1]

print(f"Topmost elements in all stacks, moving one crate at a time: {top}")

# Part 2

part2Stacks = []
for stack in stacks:
    part2Stacks.append(stack[:])

for inst in instructions:
    count = inst[0]
    sourceIdx = inst[1]
    destIdx = inst[2]
    temp = []
    for _ in range(0, count):
        temp.append(part2Stacks[sourceIdx].pop())
    for _ in range(0, count):
        part2Stacks[destIdx].append(temp.pop())

top = ""
for stack in part2Stacks:
    top += stack[len(stack) - 1]

print(f"Topmost elements in all stacks, moving multiple crates at a time: {top}")
