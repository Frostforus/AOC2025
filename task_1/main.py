def get_number_of_zeroes_from_file(input_file: str) -> int:
    """
    Returns the number of zeroes from the given input file.
    Assumes that the input file has the following format:
    Line[0] = "R" or "L"
    Line[1:] = any number 0-99
    """

    def yield_line(input_file):
        with open(input_file) as f:
            for line in f:
                yield line


    current_number = 50
    z_count = 0

    # Assume input.txt is valid
    for line in yield_line(input_file):
        # First character of each line is the direction,
        # hence to get the numerical equivalent we will multiply by -1 if going left
        direction = 1 if line[0] == "R" else -1

        steps = int(line[1:])

        # Since the dial is circular and has 100 numbers, we can simulate this by getting the modular.
        current_number = (current_number + steps * direction) % 100

        # As the password will be the number of 0's reached after each rotation we increment the `z_count` variable
        if current_number == 0:
            z_count += 1

    return z_count


if __name__ == '__main__':
    print(get_number_of_zeroes_from_file("input.txt"))
