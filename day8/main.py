from typing import TypeVar, Generator

with open('input.txt') as fileInput:
    inputLines: list[str] = fileInput.readlines()

forest: list[list[int]] = []

for rowIndex, line in enumerate(inputLines):
    line = line.rstrip()  # Remove line ending

    forestRow: list[int] = []
    for tree in line:
        forestRow.append(int(tree))
    forest.append(forestRow)

T = TypeVar('T')
Position = tuple[int, int]


# noinspection PyShadowingNames
def iterate_line_in_plane(plane: list[list[T]], start_x: int, start_y: int, x_change: int, y_change: int) \
        -> Generator[tuple[T, Position], None, None]:
    x = start_x
    y = start_y
    while len(plane) > y >= 0 and len(plane[y]) > x >= 0:
        yield plane[y][x], (x, y)
        x += x_change
        y += y_change


forest_height = len(forest)
forest_width = len(forest[0])  # Assume forest is not sized as 1


# Part 1
# noinspection PyShadowingNames
def check_tree_visibilities(visible_trees: set[Position], forest: list[list[int]],
                            start_x: int, start_y: int, x_change: int, y_change: int):
    last_known_height: int = -1  # Account for trees with height 0 on the edge
    for height, position in iterate_line_in_plane(forest, start_x, start_y, x_change, y_change):
        if height > last_known_height:
            last_known_height = height
            visible_trees.add(position)


visible_trees: set[Position] = set()
for y in range(0, forest_height):
    for x in range(0, forest_width):
        if y == 0:  # Along top edge
            check_tree_visibilities(visible_trees, forest, x, y, 0, 1)
        if y == forest_height - 1:  # Along bottom edge
            check_tree_visibilities(visible_trees, forest, x, y, 0, -1)
        if x == 0:  # Along left edge
            check_tree_visibilities(visible_trees, forest, x, y, 1, 0)
        if x == forest_width - 1:  # Along right edge
            check_tree_visibilities(visible_trees, forest, x, y, -1, 0)

print("Amount of visible trees is", len(visible_trees))


# Part 2
# noinspection PyShadowingNames
def calculate_scenic_score(forest: list[list[int]], start_x: int, start_y: int, x_change: int, y_change: int) -> int:
    scenic_score: int = 0
    our_height: int = forest[y][x]
    for height, position in iterate_line_in_plane(forest, start_x, start_y, x_change, y_change):
        if position == (start_x, start_y):
            continue  # Skip the starting position
        scenic_score += 1
        if height >= our_height:
            break
    return scenic_score


highest_score = 0
for y in range(0, forest_height):
    for x in range(0, forest_width):
        scenic_score: int = (
            calculate_scenic_score(forest, x, y, 1, 0)) * \
            calculate_scenic_score(forest, x, y, -1, 0) * \
            calculate_scenic_score(forest, x, y, 0, 1) * \
            calculate_scenic_score(forest, x, y, 0, -1)
        highest_score = max(scenic_score, highest_score)

print("Highest scenic score possible is", highest_score)
