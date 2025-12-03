import timeit
from collections.abc import Iterator


def yield_line(input_file: str) -> Iterator[str]:
    """
    Yield lines from a file one at a time.

    Args:
        input_file: Path to the file to read.

    Yields:
        str: Each line from the file, striping the newline character.
    """
    with open(input_file) as f:
        for line in f:
            yield line.strip()


def check_zero_passes(initial: int, addend: int, dial_size: int = 100) -> int:
    """
    Calculate the number of times a dial passes or stops on zero.

    Given a starting position on a 0-`dial_size` dial and a movement amount,
    determines how many times the dial crosses or lands on position 0.

    Args:
        initial: Starting position on the dial (0-`dial_size`).
        addend: Amount to move (positive for right, negative for left).
        dial_size: How big the dial is, default to 100.

    Returns:
        The number of times zero is passed or reached during the movement.
    """
    passes = abs(addend) // dial_size
    partial = abs(addend) % dial_size

    if addend < 0 and initial != 0:
        if partial >= initial:
            passes += 1
    else:
        if partial + initial >= dial_size:
            passes += 1

    return passes


def get_number_of_zeroes_from_file(input_file: str, starting_number: int = 50, dial_size: int = 100) -> int:
    """
    Count total zero crossings from dial movements specified in a file.

    Reads movement instructions from a file and simulates a dial starting
    at the given position, counting how many times it passes or lands on zero.

    Args:
        input_file: Path to file with movement instructions.
            Expected format per line: "<direction><steps>"
            where direction is 'R' (right) or 'L' (left),
            and steps is a positive integer.
        starting_number: Where the dial initial starts, default to 50.
        dial_size: How big the dial is, default to 100.

    Returns:
        Total number of times the dial passed or stopped on zero.
    """
    current_number = starting_number
    z_count = 0

    for line in yield_line(input_file):
        direction = 1 if line[0] == "R" else -1
        steps = int(line[1:]) * direction

        z_count += check_zero_passes(current_number, steps, dial_size)
        current_number = (current_number + steps) % dial_size

    return z_count


if __name__ == '__main__':
    number_of_runs = 10000
    time_taken = timeit.timeit(
        lambda: get_number_of_zeroes_from_file("input.txt"),
        number=number_of_runs
    )
    print(f"Average over {number_of_runs} runs: {time_taken / number_of_runs:.4f}s")
