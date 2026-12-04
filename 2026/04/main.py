FILENAME = "input.txt"


def get_input() -> list[str]:
    string_list = list()

    with open(FILENAME) as file:
        for line in file.readlines():
            string_list.append(line.strip())

    return string_list


def minimal_match(code: str) -> int:
    for p in range(1, len(code) + 1):
        if all(len(set(code[i::p]) - {"?"}) <= 1 for i in range(p)):
            return p

    return -1


def part_1():
    barcodes = get_input()
    result = 0

    for code in barcodes:
        result += minimal_match(code)

    print(f"Answer is {result}")


def part_2():
    barcode = "".join(get_input())
    result = minimal_match(barcode)

    print(f"Answer is {result}")


if __name__ == "__main__":
    # part_1()
    # part_2()
    pass
