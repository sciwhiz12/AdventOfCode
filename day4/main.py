
with open('input.txt') as fileInput:
    inputLines = fileInput.readlines()


def parse_sections(sections):
    split = sections.split('-')
    start = int(split[0])
    end = int(split[1])
    return set(i for i in range(start, end + 1))  # end is exclusive


fullOverlap = 0
anyOverlap = 0
for line in inputLines:
    pairSplit = line.rstrip().split(',')
    firstSections = parse_sections(pairSplit[0])
    secondSections = parse_sections(pairSplit[1])

    if firstSections <= secondSections or secondSections <= firstSections:
        fullOverlap += 1
        anyOverlap += 1
    elif len(firstSections & secondSections) > 0:
        anyOverlap += 1

print(f"Pairs which one fully overlaps the other: {fullOverlap}")
print(f"Pairs which one overlaps with the other: {anyOverlap}")
