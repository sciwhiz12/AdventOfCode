with open('input.txt') as fileInput:
    inputLines = fileInput.readlines()

# Don't forget to initialize first elf
elves = {1: 0}
elfNumber = 1
for line in inputLines:
    if line.strip() == '':
        # Empty line -- next elf
        elfNumber += 1
        elves[elfNumber] = 0
    else:
        elves[elfNumber] += int(line)

# Inverse lookup
elvesInverse = {v: k for k, v in elves.items()}

sortedElfCalories = sorted(elvesInverse)

# Last element in sorted list is largest element
highestCalories = sortedElfCalories[-1]

print(f"Highest amount of calories carried by a single elf is {highestCalories} calories")

# Find elves with three highest calories
top3Calories = 0
for i in range(-3, 0):  # [-3,0)
    top3Calories += sortedElfCalories[i]

print(f"Top three elves with highest carried calories total to {top3Calories} calories")
