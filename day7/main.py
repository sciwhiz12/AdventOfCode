from enum import Enum, auto
from typing import cast

with open('input.txt') as fileInput:
    inputLines: list[str] = fileInput.readlines()


class Entry:
    size: int = 0


class File(Entry):
    def __init__(self, size):
        self.size = size

    def __str__(self):
        return str(self.size)

    def __repr__(self):
        return f"File({self.size})"


class Directory(Entry):
    children: dict[str, Entry]

    def __init__(self):
        self.children = dict()

    def __str__(self):
        return f"<size: {self.size}, children: {self.children}>"

    def __repr__(self):
        return str(self)


# Lines in the input can be differentiated with whether they begin with a `$`
# If they have a `$`, then it is a command line, which may either be a `cd` (change directory) or a `ls` (list)
# If they don't have a `$`, then it is the output of `ls`

# Command lines have four variations:
# - `cd /` which changes the current directory to the root directory
# - `cd <dir>`, which changes the current directory to the named subdirectory
# - `cd ..`, which changes to the parent directory of the current directory
# - `ls`, which lists the contents of the current directory

# Listing output lines have two variations:
# - `<size> <filename>` shows the size of a file in the current directory
# - `dir <dirname>` shows a subdirectory

class LineType(Enum):
    COMMAND = auto()
    FILE = auto()
    DIRECTORY = auto()


# Parse the lines into instructions
instructions: list[tuple[LineType.COMMAND, list[str]] |
                   tuple[LineType.FILE, int, str] |
                   tuple[LineType.DIRECTORY, str]] = []
for line in inputLines:
    line = line.rstrip()  # Remove trailing newline
    split: list[str] = line.split(" ")

    match split[0]:
        case '$':  # Command
            instructions.append((LineType.COMMAND, split[1:]))
        case digit if digit.isdigit():  # File
            instructions.append((LineType.FILE, int(digit), split[1]))
        case 'dir':  # Directory
            instructions.append((LineType.DIRECTORY, split[1]))
        case _:
            raise AssertionError("Unknown line type for: " + line)

# Process instructions to build the file tree
rootDirectory: Directory = Directory()
directoryStack: list[Directory] = [rootDirectory]

for inst in instructions:
    match inst[0]:
        case LineType.FILE:
            directoryStack[-1].children[inst[2]] = File(inst[1])
            for d in reversed(directoryStack):  # Update directory sizes
                d.size += inst[1]
        case LineType.DIRECTORY:
            directoryStack[-1].children[inst[1]] = Directory()
        case LineType.COMMAND:
            command = inst[1]
            match command[0]:
                case 'cd':
                    dirName: str = command[1]
                    if dirName == '/':  # Root directory
                        directoryStack.clear()
                        directoryStack.append(rootDirectory)
                    elif dirName == '..':  # Previous directory
                        directoryStack.pop()
                    else:  # Subdirectory
                        currentDir: Directory = directoryStack[-1]

                        if dirName in currentDir.children:
                            directoryStack.append(cast(Directory, currentDir.children[dirName]))
                case 'ls':
                    pass  # noop


# Part 1
def directory_traversal(dirs: dict[Directory, tuple[str, int]], name: str, to_traverse: Directory) -> None:
    dirs[to_traverse] = (name, to_traverse.size)
    for child_name, child in to_traverse.children.items():
        if type(child) is Directory:
            directory_traversal(dirs, child_name, cast(Directory, child))


directorySizes: dict[Directory, tuple[str, int]] = dict()
directory_traversal(directorySizes, '/', rootDirectory)

totalSizes = 0
for _, info in directorySizes.items():
    if info[1] <= 100_000:
        totalSizes += info[1]
print("Sum of total sizes of directories over 100000 is", totalSizes)

# Part 2

totalSpace = 70_000_000
requiredEmptySpace = 30_000_000
currentEmptySpace = totalSpace - rootDirectory.size

lowestDirectorySize = totalSpace
for directory, info in directorySizes.items():
    if directory == rootDirectory:  # Skip the root directory
        continue
    spaceAfterDeletion = currentEmptySpace + info[1]
    if requiredEmptySpace <= spaceAfterDeletion and info[1] <= lowestDirectorySize:
        lowestDirectorySize = info[1]
print("Size of smallest directory is", lowestDirectorySize)
