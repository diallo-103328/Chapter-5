# Chapter 5 Assignment
# Convert Base-32 to Octal using dictionaries

# This dictionary tells the computer what each Base-32
# letter or number means.
base32_values = {
    '0': 0,
    '1': 1,
    '2': 2,
    '3': 3,
    '4': 4,
    '5': 5,
    '6': 6,
    '7': 7,
    '8': 8,
    '9': 9,
    'A': 10,
    'B': 11,
    'C': 12,
    'D': 13,
    'E': 14,
    'F': 15,
    'G': 16,
    'H': 17,
    'I': 18,
    'J': 19,
    'K': 20,
    'L': 21,
    'M': 22,
    'N': 23,
    'O': 24,
    'P': 25,
    'Q': 26,
    'R': 27,
    'S': 28,
    'T': 29,
    'U': 30,
    'V': 31
}

# This dictionary helps change numbers into octal digits.
octal_digits = {
    0: '0',
    1: '1',
    2: '2',
    3: '3',
    4: '4',
    5: '5',
    6: '6',
    7: '7'
}

#I Ask the user for a Base-32 number.
base32_number = input("Enter a Base-32 number (0-9, A-V): ").upper()

#I Check if the number is valid.
valid = True

for digit in base32_number:
    if digit not in base32_values:
        valid = False

if not valid or base32_number == "":
    print("Invalid Base-32 number.")
else:
    # I Change the Base-32 number into a regular number.
    decimal_number = 0

    for digit in base32_number:
        decimal_number = decimal_number * 32 + base32_values[digit]

    #I Change the regular number into octal.
    if decimal_number == 0:
        octal_number = '0'
    else:
        octal_number = ''

        while decimal_number > 0:
            remainder = decimal_number % 8
            octal_number = octal_digits[remainder] + octal_number
            decimal_number = decimal_number // 8

    # this Show the answer.
    print("Base-32 number:", base32_number)
    print("Octal number:", octal_number)
