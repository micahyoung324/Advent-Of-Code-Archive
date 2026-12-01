from operator import add, mul

FILENAME = "input.txt"


def get_input() -> tuple[list[list[str]], list[str]]:
    num_grid = list()

    count_num_line = 0

    with open(FILENAME) as file:
        for line in file:
            if line[0] in "+*":
                operator_str = line
                break
            count_num_line += 1

    whitespace_list = list()
    curr_space = 0

    operator_str += "+"

    for ch in operator_str:
        if ch in "+*":
            whitespace_list.append(curr_space)
            curr_space = 0
        else:
            curr_space += 1

    operator_str = operator_str[:-1]
    whitespace_list.pop(0)

    with open(FILENAME) as file:
        for line in file.readlines():
            if line[0] in "+*":
                break

            this_row = list()
            index = 0

            for col_len in whitespace_list:
                this_row.append(line[index : index + col_len])
                index += col_len + 1

            num_grid.append(this_row)

    return num_grid, operator_str.split()


def part_1():
    num_grid, operator_list = get_input()
    result = 0

    for i in range(len(operator_list)):
        if operator_list[i] == "+":
            this_op = add
            this_result = 0
        else:
            this_op = mul
            this_result = 1

        for j in range(len(num_grid)):
            this_result = this_op(this_result, int(num_grid[j][i]))

        result += this_result

    print(f"Answer is {result}")


def part_2():
    num_grid, operator_list = get_input()
    result = 0

    for i in range(len(operator_list)):
        if operator_list[i] == "+":
            this_op = add
            this_result = 0
        else:
            this_op = mul
            this_result = 1

        for index in range(len(num_grid[0][i])):
            this_num = ""
            for j in range(len(num_grid)):
                this_num += num_grid[j][i][index]

            this_result = this_op(this_result, int(this_num))

        result += this_result

    print(f"Answer is {result}")


if __name__ == "__main__":
    # part_1()
    # part_2()
    pass
