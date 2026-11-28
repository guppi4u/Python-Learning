
"""
The Luhn algorithm, also known as the "modulus 10" or "mod 10" algorithm, is a simple checksum formula used to validate a variety of identification numbers, like credit card numbers. These are the steps to validate a number using the Luhn algorithm:

    Starting from the right, and excluding the rightmost digit (the check digit), double the value of every other digit.
    If the result of doubling a digit is greater than 9, sum the digits to get a single digit. Alternatively, you can subtract 9 from the result.
    Take the sum of all the digits including the check digit.
    If the sum of all the digits is a multiple of 10, then the number is valid; else it is not valid.

"""

def verify_card_number(card_number):
    card_translation = str.maketrans({'-': '', ' ': ''}) # using str.maketrans() to remove hyphens and spaces from the card number
    translated_card_number = card_number.translate(card_translation) # cleaning the card number by removing hyphens and spaces

    sum_of_odd_digits = 0 # initializing the sum of odd digits to 0
    card_number_reversed = translated_card_number[::-1] # reversing the card number to process it from right to left
    odd_digits = card_number_reversed[::2] #

    for digit in odd_digits: # iterating through the odd digits of the reversed card number
        sum_of_odd_digits += int(digit) # adding the integer value of each odd digit to the sum_of_odd_digits

    sum_of_even_digits = 0 # initializing the sum of even digits to 0
    even_digits = card_number_reversed[1::2] #
    for digit in even_digits:
        number = int(digit) * 2
        if number >= 10:
            number = (number // 10) + (number % 10)
        sum_of_even_digits += number

    total = sum_of_odd_digits + sum_of_even_digits
    if total % 10 == 0:
        return 'VALID!'
    else:
        return 'INVALID!'

# Example usage
print(verify_card_number('4111-1111-4555-1142'))