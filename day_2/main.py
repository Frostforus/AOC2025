import timeit
from typing import Tuple, List


def get_line_from_file(file):
    with open(file) as f:
        return f.readline().strip()


def get_ranges_from_string(string: str) -> list[tuple[int, ...]]:
    """
    Return a list of tuples, signifying the ranges, from the single line in the file.

    """
    return [tuple(int(num) for num in _range.split("-")) for _range in string.split(sep=",")]


def check_repeating(number):
    number_as_string = str(number)
    length = len(number_as_string)
    if length % 2 != 0:
        return False

    halfway = int(length / 2)

    return number_as_string[:halfway] == number_as_string[halfway:]


def get_repeating_numbers_from_ranges(ranges):
    sum = 0
    for _range in ranges:
        for i in range(_range[0], _range[1] + 1):
            if check_repeating(i):
                sum += i
    return sum


def generate_repeating_numbers_in_range(_range):
    # get valid lengths
    valid_lengths = []
    _0_length = len(str(_range[0]))
    _1_length = len(str(_range[1]))
    for length in range(_0_length, _1_length + 1):
        if length % 2 == 0:
            valid_lengths.append(length)
    _return_list = []

    # generate first half
    for (length) in valid_lengths:
        length_by_2 = int(length / 2)
        # if first one isn't the correct length then we need to push the starting number up
        if int(_0_length / 2) != length_by_2:
            starting_number = 10 ** (length_by_2 - 1)
        else:
            starting_number = int(str(_range[0])[:length_by_2])

        ending_number = 10 ** length_by_2
        for i in range(starting_number, ending_number):
            possible_number = int(str(i) + str(i))
            if possible_number > _range[1]:
                break
            if possible_number < _range[0]:
                continue
            _return_list.append(possible_number)

    return _return_list


def generate_repeating_numbers_from_ranges(ranges):
    _sum = 0
    for _range in ranges:
        _sum += sum(generate_repeating_numbers_in_range(_range))
    return _sum


def unoptimized_run(file="input.txt"):
    line = get_line_from_file(file)
    ranges = get_ranges_from_string(line)
    return get_repeating_numbers_from_ranges(ranges)


def optimized_run(file="input.txt"):
    line = get_line_from_file(file)
    ranges = get_ranges_from_string(line)
    return generate_repeating_numbers_from_ranges(ranges)


def run_time_test(function, number_of_runs=100):
    time_taken = timeit.timeit(
        lambda: function("input.txt"),
        number=number_of_runs
    )
    print(f"{function.__name__}: Average over {number_of_runs} runs: {time_taken / number_of_runs:.5f}s")


if __name__ == '__main__':
    # 25665105012
    # 18700015741
    # correct: 18700015741
    run_time_test(unoptimized_run)
    run_time_test(optimized_run)
