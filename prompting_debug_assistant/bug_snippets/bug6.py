def count_vowels(text):
    """Return how many vowels the text contains."""
    vowels = "aeiouAEIOU"
    count = 0
    for letter in text
        if letter in vowels:
            count += 1
    return count


def main():
    words = ["python", "debugging", "assistant"]
    for word in words:
        print(word, count_vowels(word))


if __name__ == "__main__":
    main()
