# stats.py

def get_num_words(file):
    with open(file) as b:
        book = b.read()
    count = book.split()
    return len(count)  # Return integer, not a formatted string

def get_num_letters(file):
    with open(file) as b:
        book = b.read().lower()
        char_counts = {}
        for char in book:
            if char in char_counts:
                char_counts[char] += 1
            else:
                char_counts[char] = 1
    return char_counts

def sort_on(item):
    return item["num"]

def sort_char_counts(chars):
    """Convert dictionary to sorted list of dictionaries by count."""
    char_list = [{"char": char, "num": count} for char, count in chars.items() if char.isalpha()]
    char_list.sort(reverse=True, key=sort_on)
    return char_list

def print_report(file):
    """Generate and print the book report."""
    total_words = get_num_words(file)
    char_counts = get_num_letters(file)
    sorted_chars = sort_char_counts(char_counts)

    print("=========== BOOKBOT ============")
    print(f"Analyzing book found at {file}...")
    print("----------- Word Count ----------")
    print(f"Found {total_words} total words")
    print("--------- Character Count -------")
    for item in sorted_chars:
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")
