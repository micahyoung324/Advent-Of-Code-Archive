FILENAME = "input.txt"

MAPPING = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def get_input() -> str:
    with open(FILENAME) as file:
        return file.readline().strip()


def part_1():
    program = "r" + get_input()
    result = 0

    for i in range(1, len(program)):
        diff = MAPPING[program[i]] - MAPPING[program[i - 1]]

        if diff <= 0:
            diff = min(6 - diff, 6 + diff)

        result += diff

    print(f"Answer is {result}")


def part_2():
    program = sorted(
        "r" + get_input(), key=lambda ch: 0 if ch == "r" else 6 - MAPPING[ch]
    )
    result = 0

    for i in range(1, len(program)):
        diff = MAPPING[program[i]] - MAPPING[program[i - 1]]

        if diff <= 0:
            diff = min(6 - diff, 6 + diff)

        result += diff

    print(f"Answer is {result}")


if __name__ == "__main__":
    # part_1()
    # part_2()
    pass
