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

    halfway = int(length/2)

    return number_as_string[:halfway] == number_as_string[halfway:]


def get_repeating_numbers_from_ranges(ranges):
    sum = 0
    for _range in ranges:
        for i in range(_range[0],_range[1] + 1):
            if check_repeating(i):
               sum += i
    return sum

if __name__ == '__main__':
    line = get_line_from_file("input.txt")
    ranges = get_ranges_from_string(line)
    sum = get_repeating_numbers_from_ranges(ranges)
    print(sum)
