import sys
from stats import count_words, count_characters, sort_letters

def get_book_text(filepath) -> str:
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    path = ""
    if len(sys.argv) == 2:
         path = sys.argv[1]
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_text = get_book_text(path)
    num_words = count_words(book_text)

    letter_count = count_characters(book_text)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count ------")
    
    sorted_letters = sort_letters(letter_count)
    
    for letter in sorted_letters:
            if letter['char'].isalpha():
                print(f"{letter['char']}: {letter['num']}")

    print("============= END ===============")

main()