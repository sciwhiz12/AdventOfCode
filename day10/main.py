from typing import NamedTuple, Callable

with open('input.txt') as fileInput:
    inputLines: list[str] = fileInput.readlines()


class Instruction(NamedTuple):
    op: str
    args: list[str]


instructions: list[Instruction] = []

for line in inputLines:
    line = line.rstrip()  # Remove line separator
    split: list[str] = line.split(" ")
    instructions.append(Instruction(split[0], split[1:] if len(split) > 1 else []))


class DelayedTask(NamedTuple):
    start_cycle: int
    delay: int
    task: Callable[..., None]


global x
x: int = 1

signal_strength_check_sum: int = 0

drawn_lines: list[str] = []
current_line: str = ""

delayed: DelayedTask | None = None
cycle: int = 1
while len(instructions) > 0 or delayed is not None:
    # Wrap around line
    if len(current_line) >= 40:
        drawn_lines.append(current_line)
        current_line = ""

    # Draw pixel
    if (x - 1) <= (cycle - 1) % 40 <= (x + 1):
        current_line += "#"
    else:
        current_line += "."

    if delayed is not None:
        # Delayed task (from prev. instruction)
        if delayed.start_cycle + delayed.delay == cycle:
            delayed.task()
            delayed = None
    elif len(instructions) > 0:
        # Read new instruction and execute
        inst: Instruction = instructions.pop(0)
        match inst.op:
            case 'noop':
                pass  # Do nothing
            case 'addx':
                change: int = int(inst.args[0])


                def add():
                    global x
                    x += change


                delayed = DelayedTask(cycle, 1, add)
    cycle += 1
    if (cycle + 20) % 40 == 0 and cycle <= 220:
        signal_strength_check_sum += cycle * x

drawn_lines.append(current_line)

print("Sum of first six interesting signal strengths is", signal_strength_check_sum)

print("Drawn output:")
for line in drawn_lines:
    print(line)
