import timeit
from typing import Iterator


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

def find_joltage():
    sum = 0
    for j, line in enumerate(yield_line("input.txt")):
        current_max = 0
        first_digit: int | None = None
        second_digit: int | None = None

        line_len = len(line)
        digits = {x: 0 for x in range(1, 10)}
        for i, num in enumerate(line):
            digits[int(num)] += 1
            # conv num here
            if not first_digit:
                first_digit = int(num)
                continue

            if int(num) > first_digit and i < line_len - 1:
                first_digit = int(num)
                second_digit = None
                continue

            if not second_digit:
                second_digit = int(num)
                continue

            if int(num) > second_digit:
                second_digit = int(num)

        current_max = first_digit * 10 + second_digit
        sum += current_max

        print(f"Line {j}: {line} -> {current_max}")
        print(digits)
    print(sum)

if __name__ == '__main__':
    number_of_runs = 100
    time_taken = timeit.timeit(
        lambda: find_joltage(),
        number=number_of_runs
    )
    print(f"Average over {number_of_runs} runs: {time_taken / number_of_runs:.4f}s")
