with open('input.txt') as fileInput:
    inputLines = fileInput.readlines()


def item_priority(item):
    # 'a' is 97, so subtract 96 to get 1 (and the rest follow)
    # Lowercased input, so we can add 26 for uppercase
    ret = ord(str.lower(item)) - 96
    if str.isupper(item):
        ret += 26
    return ret


# Part 1

prioritySum = 0
for line in inputLines:
    line = line.rstrip()  # Remove line separator

    length = len(line)
    firstCompartment = set(line[0:length // 2])
    secondCompartment = set(line[length // 2:length])

    sharedItem = (firstCompartment & secondCompartment).pop()
    sharedItemPriority = item_priority(sharedItem)
    prioritySum += sharedItemPriority

print(f"Sum of priorities of items shared between both compartments in all rucksacks is {prioritySum}")

# Part 2

badgePrioritySum = 0
for i in range(0, len(inputLines), 3):
    # Don't forget about the line separator
    firstSack = set(inputLines[i].strip())
    secondSack = set(inputLines[i + 1].strip())
    thirdSack = set(inputLines[i + 2].strip())

    badge = (firstSack & secondSack & thirdSack).pop()
    badgePrioritySum += item_priority(badge)

print(f"Sum of badge priorities is {badgePrioritySum}")
