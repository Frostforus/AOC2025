def yield_line(input_file):
    with open(input_file) as f:
        for line in f:
            yield line

#6700
def check_zero_passes(current_number: int, new_number: int):
    sum = current_number + new_number

    zero_passes = 0

    if sum > 0:
        zero_passes += abs(sum // 100)
    elif sum < 0:
        if current_number > 0:
            zero_passes += abs(sum // 100)
            if sum % 100 == 0:
                zero_passes += 1
        elif sum %100 != 0 :
            zero_passes += abs(sum // 100) - 1
        else:
            zero_passes += abs(sum // 100)
    elif sum == 0:
        zero_passes += 1

    return zero_passes


def get_number_of_zeroes_from_file(input_file: str) -> int:
    """
    Task 1
    Returns the number of zeroes from the given input file.
    Assumes that the input file has the following format:
    Line[0] = "R" or "L"
    Line[1:] = any number
    """

    current_number = 50
    z_count = 0

    # Assume input.txt is valid
    for line in yield_line(input_file):
        # First character of each line is the direction,
        # hence to get the numerical equivalent we will multiply by -1 if going left
        direction = 1 if line[0] == "R" else -1

        # Get steps with direction
        steps = int(line[1:]) * direction

        z_count += check_zero_passes(current_number, steps)
        # Since the dial is circular and has 100 numbers, we can simulate this by getting the modular.

        current_number = (current_number + steps) % 100

    return z_count


def get_new_number_of_zeroes_from_file(input_file: str) -> int:
    """
    Task 2
    Returns the number of times 0 was passed or hit while rotating the dial
    """

    return


if __name__ == '__main__':
    print(get_number_of_zeroes_from_file("input.txt"))
