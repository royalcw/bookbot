def count_words(input_text) -> int:
    num_words = len(input_text.split())
    return num_words

def count_characters(input_text) -> dict:
    letter_count = {}
    for letter in input_text.lower():
        if letter not in letter_count:
            letter_count[letter] = 1
        else:
            letter_count[letter] += 1
    
    return letter_count

def sort_on(items):
    return items["num"]

def sort_letters(letter_count):
    letter_list = []
    for letter in letter_count:
        letter_list.append({"char": letter, "num": letter_count[letter]})
    
    letter_list.sort(reverse=True, key=sort_on)
    
    # print(letter_list)
        

    

    return letter_list

