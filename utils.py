import timeit
from collections.abc import Callable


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
