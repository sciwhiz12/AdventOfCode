from enum import Enum

with open('input.txt') as fileInput:
    inputLines = fileInput.readlines()


class Round(Enum):
    OPPONENT_WINS = 0
    DRAW = 3
    SELF_WINS = 6

    def opposite(self):
        match self:
            case Round.OPPONENT_WINS:
                return Round.SELF_WINS
            case Round.SELF_WINS:
                return Round.OPPONENT_WINS
            case _:
                return Round.DRAW


class Play(Enum):
    ROCK = 1
    PAPER = 2
    SCISSORS = 3

    def check(self, opponent):
        return self.truthtable()[opponent]

    def truthtable(self):
        match self:
            case Play.ROCK:
                return {
                    Play.ROCK: Round.DRAW,
                    Play.PAPER: Round.OPPONENT_WINS,
                    Play.SCISSORS: Round.SELF_WINS
                }
            case Play.PAPER:
                return {
                    Play.ROCK: Round.SELF_WINS,
                    Play.PAPER: Round.DRAW,
                    Play.SCISSORS: Round.OPPONENT_WINS
                }
            case Play.SCISSORS:
                return {
                    Play.ROCK: Round.OPPONENT_WINS,
                    Play.PAPER: Round.SELF_WINS,
                    Play.SCISSORS: Round.DRAW
                }


play_conversion = {
    'A': Play.ROCK,
    'X': Play.ROCK,
    'B': Play.PAPER,
    'Y': Play.PAPER,
    'C': Play.SCISSORS,
    'Z': Play.SCISSORS,
}

runningTotal = 0
for line in inputLines:
    # "A X" => ["A", "X\n"]
    splitLine = line.split(' ')
    opponentPlay = play_conversion[splitLine[0].strip()]
    myPlay = play_conversion[splitLine[1].strip()]

    runningTotal += myPlay.value + myPlay.check(opponentPlay).value

print(f"Part 1 final score is {runningTotal}")

# Part 2
result_conversion = {
    'X': Round.OPPONENT_WINS,
    'Y': Round.DRAW,
    'Z': Round.SELF_WINS
}

runningTotal = 0
for line in inputLines:
    # "A X" => ["A", "X\n"]
    splitLine = line.split(' ')
    opponentPlay = play_conversion[splitLine[0].strip()]
    desiredResult = result_conversion[splitLine[1].strip()]

    opponentTable = opponentPlay.truthtable()
    neededSelfPlay = next(k for k, v in opponentTable.items() if v == desiredResult.opposite())

    runningTotal += neededSelfPlay.value + desiredResult.value

print(f"Part 2 final score is {runningTotal}")
