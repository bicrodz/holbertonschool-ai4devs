def moving_average(values, window):
    """Return the average of every consecutive group of `window` values."""
    if window <= 0 or window > len(values):
        return []

    averages = []
    for start in range(len(values) - window + 1):
        group = values[start:start + window]
        averages.append(sum(group) / window)
    return averages


def main():
    temperatures = [20, 22, 21, 25, 27, 26]
    result = moving_average(temperatures, 3)
    print("Moving averages:", result)
    print("Expected 4 values, got", len(result))

    assert len(result) == 4
    assert result == [21.0, 68 / 3, 73 / 3, 26.0]
    assert moving_average([1, 2, 3], 3) == [2.0]
    assert moving_average([1, 2, 3], 4) == []
    assert moving_average([1, 2, 3], 0) == []
    assert moving_average([], 1) == []
    print("All tests passed")


if __name__ == "__main__":
    main()
