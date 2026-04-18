from typing import NamedTuple

with open('input.txt') as fileInput:
    inputLines: list[str] = fileInput.readlines()


class Position(NamedTuple):
    x: int
    y: int


def find_new_tail_position(tail_pos: Position, head_pos: Position) -> Position:
    # Assume that our head and tail are not touching
    new_tail_x = tail_pos.x
    new_tail_y = tail_pos.y

    if head_pos.y < tail_pos.y:  # Head is above tail
        new_tail_y -= 1  # Move tail up one space
    if tail_pos.y < head_pos.y:  # Head is below tail
        new_tail_y += 1  # Move tail down one space

    if head_pos.x < tail_pos.x:  # Head is to the left of tail
        new_tail_x -= 1  # Move tail left one space
    if tail_pos.x < head_pos.x:  # Head is to the right of tail
        new_tail_x += 1  # Move tail right one space

    return Position(new_tail_x, new_tail_y)


def are_positions_touching(pos_a: Position, pos_b: Position) -> bool:
    return abs(pos_a.x - pos_b.x) <= 1 and abs(pos_a.y - pos_b.y) <= 1


def move_position(pos: Position, direction: str) -> Position:
    x: int = pos.x
    y: int = pos.y
    match direction:
        case 'L':
            x -= 1
        case 'R':
            x += 1
        case 'U':
            y -= 1
        case 'D':
            y += 1
    return Position(x, y)


class MoveInstruction(NamedTuple):
    direction: str
    count: int


instructions: list[MoveInstruction] = []
for line in inputLines:
    line = line.rstrip()
    split: list[str] = line.split(" ")
    instructions.append(MoveInstruction(split[0], int(split[1])))


# noinspection PyShadowingNames
def simulate_rope(instructions: list[MoveInstruction], knot_count: int) -> set[Position]:
    head = Position(0, 0)
    other_knots_count = knot_count - 1  # -1 because we always define the head knot
    others: list[Position] = [Position(0, 0) for _ in range(0, other_knots_count)]
    tail_visited_positions: set[Position] = {others[-1]}
    for inst in instructions:
        for _ in range(0, inst.count):
            head = move_position(head, inst.direction)
            prev = head
            for knot_idx, current in enumerate(others):
                if not are_positions_touching(prev, current):
                    current = find_new_tail_position(current, prev)
                    others[knot_idx] = current
                prev = current
            tail_visited_positions.add(others[-1])
    return tail_visited_positions


# Part 1
print("Amount of positions visited at least once by tail of 2-knot rope is", len(simulate_rope(instructions, 2)))

# Part 2
print("Amount of positions visited at least once by tail of 10-knot rope is", len(simulate_rope(instructions, 10)))
