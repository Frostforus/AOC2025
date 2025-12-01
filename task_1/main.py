def yield_line(input_file):
    with open(input_file) as f:
        for line in f:
            yield line


def check_zero_passes(initial: int, addend: int) -> int:
    """
    Task 2 calculate the total number of times the dial passes or stops on 0.
    return the number of passes
    """
    passes = abs(addend) // 100
    last2_sig = abs(addend) - (abs(addend) // 100 * 100)

    if addend < 0 and initial != 0:
        if last2_sig >= initial:
            passes += 1
    else:
        if last2_sig + initial >= 100:
            passes += 1

    return passes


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
        current_number = (current_number + steps) % 100

    return z_count


if __name__ == '__main__':
    print(get_number_of_zeroes_from_file("input.txt"))
