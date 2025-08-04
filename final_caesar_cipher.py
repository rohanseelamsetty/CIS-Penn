"""
Name: Rohan Seelamsetty
PennKey: rohanks
Recitation: 207
Program Execution: python caesar.py <operator> <file> <key>
Description: Takes in the inputs in the form of the necessary files, keys, and operators (crack, encrypt, decrypt) to execute on the operator
"""

import sys

# Defining the string to symbol conversion


def string_to_symbol_list(message: str) -> list[int]:
    symbol_list = []
    for character in message.upper():
        symbols = ord(character) - 65
        symbol_list.append(symbols)
    return symbol_list

# Defining the function for converting from symbols to string
def symbol_list_to_string(symbol_list: list[int]) -> str:
    string_list = []
    word = ""
    for symbols in symbol_list:
        string_list.append(chr(symbols + 65))
    for letters in string_list:
        word += letters
    return word

# Defining the function for shifting
def shift(symbol: int, offset: int) -> int:
    shifted_symbol = symbol + offset
    if shifted_symbol > 25:
        shifted_symbol = shifted_symbol % 26
    if 0 <= symbol <= 25:
        return shifted_symbol
    return symbol

# Defining the function for unshifting
def unshift(symbol: int, offset: int) -> int:
    offset = offset * -1
    unshifted_symbol = symbol + offset
    if 0 <= symbol <= 25:
        return unshifted_symbol % 26
    return symbol

# Defining the function for encrypting
def encrypt(message: str, key: int) -> str:
    encoded_symbols = string_to_symbol_list(message)
    shifted_symbols = []
    for symbol in encoded_symbols:
        shifted_symbols.append(shift(symbol, key))
    str_form = symbol_list_to_string(shifted_symbols)

    return str_form

# Defining the function for decryption
def decrypt(cipher: str, key: int) -> str:
    encoded_cipher = string_to_symbol_list(cipher)
    unshifted_cipher = []
    for character in encoded_cipher:
        unshifted_cipher.append(unshift(character, key))
    decrypted_form = symbol_list_to_string(unshifted_cipher)

    return decrypted_form

# Building the function to get letter frequencies

def get_letter_frequencies(frequencies_filename: str) -> list[float]:
    files = open(frequencies_filename, "r")
    frequencies = [float(line.strip()) for line in files.readlines()]
    files.close()
    return frequencies

# Building the function to find frequencies

def find_frequencies(symbols: list[int]) -> list[float]:
    letter_counts = []
    for i in range(26):
        letter_counts.append(0)
    total_letters = 0
    for symbol in symbols:
        if 0 <= symbol <= 25:
            letter_counts[symbol] += 1
            total_letters += 1
    if total_letters == 0:
        return letter_counts

    frequencies = []
    for count in letter_counts:
        frequencies.append(count/total_letters)
    return frequencies

# Building the function for score frequencies

def score_frequencies(expected_frequencies: list[float], actual_frequencies: list[float]) -> float:
    score = 0
    for i in range(26):
        score += abs(actual_frequencies[i] - expected_frequencies[i])
    return score

# Setting up the crack function

def crack(cipher_text: str, english_frequencies: float):
    best_score = float(999999999999999999)
    best_message = ""
    for key in range(26):
        decrypted_message = decrypt(cipher_text, key)
        decrypted_frequencies = find_frequencies(
            string_to_symbol_list(decrypted_message))
        score = score_frequencies(english_frequencies, decrypted_frequencies)
        if score < best_score:
            best_score = score
            best_message = decrypted_message
    return best_message

# Main for running code
# Description: Takes in the inputs in the form of the necessary files, keys, and operators (crack, encrypt, decrypt) to execute on the operator

def main():

    operation = sys.argv[1]
    file_name = sys.argv[2]

    file_action = open(file_name, "r")
    message = file_action.read().strip()
    file_action.close()

    if operation == "encrypt":
        key = int(sys.argv[3])
        result = encrypt(message, key)
    elif operation == "decrypt":
        key = int(sys.argv[3])
        result = decrypt(message, key)
    elif operation == "crack":
        frequencies_file = sys.argv[3]
        english_frequencies = get_letter_frequencies(frequencies_file)
        result = crack(message, english_frequencies)
    print(result)
    return (result)


# This snippet sets the main() function as the entry-point to the program.
if __name__ == "__main__":
    main()
