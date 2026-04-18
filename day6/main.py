
with open('input.txt') as fileInput:
    inputLine = fileInput.readline().rstrip()


def find_index(line, size):
    """
    Finds the first slice of the given size (in characters) which has no repeated characters, and returns the
    index of the last character in the slice.
    :param line: input line
    :param size: amount of characters in the slice
    :return: index of the last character of the found slice
    """
    idx_size = size - 1
    slice_idx = idx_size  # Start at the first possible slice
    while slice_idx < len(line):
        spliced = line[slice_idx - idx_size:slice_idx + 1]  # +1, because end is exclusive
        if len(set(spliced)) == size:  # No duplicates
            break
        slice_idx += 1
    return slice_idx


# Part 1

startOfPacketEndIdx = find_index(inputLine, 4)
print(f"Found start-of-packet marker after {startOfPacketEndIdx + 1} characters")

# Part 2

startOfMessageEndIdx = find_index(inputLine, 14)
print(f"Found start-of-message marker after {startOfMessageEndIdx + 1} characters")
