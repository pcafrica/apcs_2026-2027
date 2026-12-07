#!/usr/bin/env python3


def website(address):
    """Extract the name from an address of the form www.<name>.com."""
    return address.split(".")[1]


def divisible(a, b):
    """Return whether a is divisible by b; b must be nonzero."""
    return a % b == 0


def listgen(n):
    """Yield 0 <= value < n in nonempty blocks of at most 10 integers.

    n must be a nonnegative integer.
    """
    for start in range(0, n, 10):
        yield list(range(start, min(start + 10, n)))


def lucky_sum(*args):
    """Sum values before the first 13, or all values if no 13 occurs."""
    if 13 in args:
        return sum(args[:args.index(13)])
    return sum(args)


if __name__ == "__main__":
    # 1. Extract the name from a simple web address.
    print(website("www.google.com"))

    # 2. Check divisibility.
    print(divisible(10, 3))
    print(divisible(6, 3))

    # 3. Square the numbers.
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print([value ** 2 for value in numbers])

    # 4. Select names whose first character is uppercase.
    names = ['Steve Irwin', 'koala', 'kangaroo', 'Australia', 'Sydney', 'desert']
    print([name for name in names if name[0].isupper()])

    # 5. Combine keys and values.
    keys = [f"key-{k}" for k in range(10)]
    vals = range(10)
    print({k: v for k, v in zip(keys, vals)})

    # 6. Catch the specific division error.
    try:
        5 / 0
    except ZeroDivisionError:
        print("I caught you!")

    # 7. Generate batches, including the final partial batch.
    g = listgen(100)
    print(next(g))
    print(next(g))
    print(next(g))
    print(list(listgen(5)))
    print(list(listgen(10)))
    print(list(listgen(0)))

    # 8. Transpose the rectangular matrix.
    matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
    print([[row[i] for row in matrix] for i in range(len(matrix[0]))])

    # 9. Stop summing at the first 13.
    print(lucky_sum(1, 2, 3, 4))
    print(lucky_sum(1, 13, 3, 4))
    print(lucky_sum(13))

    # 10. Separate the EEG signals and events.
    signal1, event1 = [8, 9], 1
    signal2, event2 = [3, 3], 2
    signal3, event3 = [2, 3], 2
    nested_list = [[signal1, event1], [signal2, event2], [signal3, event3]]

    eeg_signals = []
    events = []
    for item in nested_list:
        eeg_signals.append(item[0])
        events.append(item[1])

    print("EEG signals (using for loop):", eeg_signals)
    print("Events (using for loop):", events)

    eeg_signals = [item[0] for item in nested_list]
    events = [item[1] for item in nested_list]
    print("EEG signals (using list comprehension):", eeg_signals)
    print("Events (using list comprehension):", events)
