from collections import Counter

FILENAME = "input.txt"


def get_input() -> list[int]:
    int_list = list()

    with open(FILENAME) as file:
        for line in file.readlines():
            int_list.append(int(line.strip()))

    return int_list


def part_1():
    input = get_input()
    result = 1

    for num_id, __ in Counter(input).most_common(3):
        result *= num_id

    print(f"Answer is {result}")


def part_2():
    input = get_input()
    result = 1

    for num_id, __ in Counter(input).most_common()[-3::]:
        result *= num_id

    print(f"Answer is {result}")


if __name__ == "__main__":
    # part_1()
    # part_2()
    pass
