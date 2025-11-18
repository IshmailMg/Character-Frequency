from typing import Dict

def char_count(text: str) -> Dict[str, int]:

    char_freq = {}

    for char in text:

        if char == "":
            continue

        if char in char_freq:
            char_freq[char] += 1
        else:
            char_freq[char] = 1

    return char_freq

print(char_count("hello"))
