def count_vowels(text):
    """Return how many vowels the text contains."""
    vowels = "aeiouAEIOU"
    count = 0
    for letter in text:
        if letter in vowels:
            count += 1
    return count


def main():
    words = ["python", "debugging", "assistant"]
    for word in words:
        print(word, count_vowels(word))

    assert count_vowels("python") == 1
    assert count_vowels("debugging") == 3
    assert count_vowels("assistant") == 3
    assert count_vowels("") == 0
    assert count_vowels("AEIOU") == 5
    assert count_vowels("rhythm") == 0
    print("All tests passed")


if __name__ == "__main__":
    main()
