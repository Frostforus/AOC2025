"""
Repeating Numbers Calculator

This module finds and sums "repeating numbers" within specified ranges.
A repeating number is one where the first half of its digits equals the second half
(e.g., 1212, 123123, 5555).

Input format: A file containing comma-separated ranges (e.g., "1-1000,2000-3000")

Two implementations are provided:
- Unoptimized: Iterates through every number in each range and checks if it repeats
- Optimized: Generates only the repeating numbers directly, skipping non-repeating ones

Usage:
    python main.py

    Expects an 'input.txt' file in the current directory containing the ranges.
"""

import timeit
from typing import Tuple, List, Callable


def get_line_from_file(file: str) -> str:
    """
    Read and return the first line from a file.

    Args:
        file: Path to the input file.

    Returns:
        The first line of the file with leading/trailing whitespace removed.
    """
    with open(file) as f:
        return f.readline().strip()


def get_ranges_from_string(string: str) -> list[tuple[int, ...]]:
    """
    Parse a comma-separated string of ranges into a list of tuples.

    Args:
        string: A string containing ranges in format "start-end,start-end,..."
                Example: "1-100,500-1000,2000-3000"

    Returns:
        A list of tuples where each tuple contains (start, end) integers.
        Example: [(1, 100), (500, 1000), (2000, 3000)]
    """
    return [tuple(int(num) for num in _range.split("-")) for _range in string.split(sep=",")]


def check_repeating(number: int) -> bool:
    """
    Check if a number is a "repeating number".

    A repeating number has an even number of digits where the first half
    equals the second half. Examples: 1212, 123123, 5555, 77.

    Args:
        number: The integer to check.

    Returns:
        True if the number is repeating, False otherwise.
        Numbers with odd digit counts always return False.
    """
    number_as_string = str(number)
    length = len(number_as_string)
    if length % 2 != 0:
        return False

    halfway = int(length / 2)

    return number_as_string[:halfway] == number_as_string[halfway:]


def get_repeating_numbers_from_ranges(ranges: list[tuple[int, ...]]) -> int:
    """
    Sum all repeating numbers found within the given ranges (brute-force approach).

    Iterates through every integer in each range and checks if it's repeating.
    This is the unoptimized O(n) approach where n is the total span of all ranges.

    Args:
        ranges: List of (start, end) tuples defining inclusive ranges to search.

    Returns:
        The sum of all repeating numbers found across all ranges.
    """
    sum = 0
    for _range in ranges:
        for i in range(_range[0], _range[1] + 1):
            if check_repeating(i):
                sum += i
    return sum


def generate_repeating_numbers_in_range(_range: tuple[int, ...]) -> list[int]:
    """
    Generate all repeating numbers within a single range (optimized approach).

    Instead of checking every number, this function directly constructs repeating
    numbers by generating valid "first halves" and duplicating them.

    Algorithm:
        1. Determine which even digit-lengths are valid for this range
        2. For each valid length, generate all possible first-halves
        3. Create the full number by concatenating the half with itself
        4. Filter to only include numbers within the range bounds

    Args:
        _range: A tuple of (start, end) defining an inclusive range.

    Returns:
        A list of all repeating numbers within the range.
    """
    # Determine which even digit-lengths could produce valid repeating numbers
    valid_lengths = []
    _0_length = len(str(_range[0]))
    _1_length = len(str(_range[1]))
    possible_divisions = range(1,_1_length)
    for length in range(_0_length, _1_length + 1):
        for div in possible_divisions:
            if length % div == 0 and div != length:
                valid_lengths.append((div,length))
    _return_list = set()

    used_lengths = {}
    # For each valid length, generate repeating numbers
    for div, length in valid_lengths: ## lenght by div isnt correct
        length_by_div = int(length / div)

        # Determine the starting "half" value
        # If the range start has fewer digits, begin at the smallest N-digit number
        # if int(_0_length / div) != length_by_div:
        #     starting_number = 10 ** (length_by_div - 1)
        # else:
        #     starting_number = int(str(_range[0])[:length_by_div])
        starting_number = 10 ** (length_by_div - 1)
        # End at the largest N-digit number (exclusive)
        ending_number = 10 ** (length_by_div )


        # Generate each repeating number by duplicating the half
        for i in range(starting_number, ending_number):
            possible_number = int(str(i) * div)
            if possible_number > _range[1]:
                break
            if possible_number < _range[0]:
                continue
            _return_list.add(possible_number)

            if not used_lengths.get(div):
                used_lengths[div] = set()
            used_lengths[div].add(possible_number)

    _list = list(_return_list)
    _list.sort()
    for x in used_lengths.keys():
        used_lengths[x] = list(used_lengths[x])
        used_lengths[x].sort()

    print(f"{_range}:{used_lengths}")
    return _return_list


def generate_repeating_numbers_from_ranges(ranges: list[tuple[int, ...]]) -> int:
    """
    Sum all repeating numbers across multiple ranges (optimized approach).

    Uses the optimized generation method to directly produce repeating numbers
    rather than checking every integer in each range.

    Args:
        ranges: List of (start, end) tuples defining inclusive ranges.

    Returns:
        The sum of all repeating numbers found across all ranges.
    """
    _sum = 0
    for _range in ranges:
        _sum += sum(list(generate_repeating_numbers_in_range(_range)))
    return _sum


def unoptimized_run(file: str = "input.txt") -> int:
    """
    Execute the brute-force solution.

    Reads ranges from the input file and checks every number in each range
    to determine if it's repeating. Simple but slow for large ranges.

    Args:
        file: Path to the input file containing comma-separated ranges.

    Returns:
        Sum of all repeating numbers found.
    """
    line = get_line_from_file(file)
    ranges = get_ranges_from_string(line)
    return get_repeating_numbers_from_ranges(ranges)


def optimized_run(file: str = "input.txt") -> int:
    """
    Execute the optimized solution.

    Reads ranges from the input file and directly generates only the
    repeating numbers, avoiding iteration over non-repeating values.
    Significantly faster for large ranges.

    Args:
        file: Path to the input file containing comma-separated ranges.

    Returns:
        Sum of all repeating numbers found.
    """
    line = get_line_from_file(file)
    ranges = get_ranges_from_string(line)
    return generate_repeating_numbers_from_ranges(ranges)


def run_time_test(function: Callable, number_of_runs: int = 100) -> None:
    """
    Benchmark a function by running it multiple times and reporting average execution time.

    Args:
        function: The function to benchmark. Must accept a file path as its only argument.
        number_of_runs: Number of times to execute the function for averaging.

    Prints:
        The function name and average execution time per run.
    """
    time_taken = timeit.timeit(
        lambda: function("input.txt"),
        number=number_of_runs
    )
    print(f"{function.__name__}: Average over {number_of_runs} runs: {time_taken / number_of_runs:.5f}s")


if __name__ == '__main__':
    # Expected output for the test input: 18700015741
    print(optimized_run("input_test.txt"))
    # run_time_test(unoptimized_run)
    # run_time_test(optimized_run) 4174379265