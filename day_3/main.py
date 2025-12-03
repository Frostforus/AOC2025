import timeit
from typing import Iterator

from utils import run_time_test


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


def find_joltage(fasz):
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
    #
    #     print(f"Line {j}: {line} -> {current_max}")
    #     print(digits)
    # print(sum)


def find_joltage_v2(file="input.txt", number_of_digits=12):
    _sum = 0
    for j, line in enumerate(yield_line(file)):
        power_digits: dict[int, None | int] = {x: None for x in range(1, number_of_digits + 1)}

        line_len = len(line)

        for i, num in enumerate(line):
            num = int(num)
            continue_flag = False

            for digit in power_digits:
                if power_digits[digit] is None:
                    power_digits[digit] = num
                    continue_flag = True
                    break

                elif num > power_digits[digit] and i < line_len - (number_of_digits - digit):
                    power_digits[digit] = num

                    for later_digit in power_digits:
                        if later_digit > digit:
                            power_digits[later_digit] = None

                    continue_flag = True
                    break

            if continue_flag:
                continue

        current_max = sum([v * 10 ** (number_of_digits - k) for (k, v) in power_digits.items()])
        _sum += current_max

    #     print(f"Line {j}: {line} -> {current_max}")
    # print(_sum)


if __name__ == '__main__':
    # 169709990062889
    #00756s
    run_time_test(find_joltage)
