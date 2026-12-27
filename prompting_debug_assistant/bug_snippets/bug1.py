def moving_average(values, window):
    """Return the average of every consecutive group of `window` values."""
    if window <= 0 or window > len(values):
        return []

    averages = []
    for start in range(len(values) - window):
        group = values[start:start + window]
        averages.append(sum(group) / window)
    return averages


def main():
    temperatures = [20, 22, 21, 25, 27, 26]
    result = moving_average(temperatures, 3)
    print("Moving averages:", result)
    print("Expected 4 values, got", len(result))


if __name__ == "__main__":
    main()
