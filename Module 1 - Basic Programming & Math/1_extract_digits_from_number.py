def extract_digits(number):
    return [int(digit) for digit in str(abs(number)) if digit.isdigit()]

"""Alternative implementation without list comprehension"""
# def extract_digits(number):
#     # Ensure the number is positive
#     number = abs(number)
#     # Convert the number to a string
#     number_str = str(number)
#     # Prepare an empty list to store digits
#     digits = []
#     # Loop through each character in the string
#     for char in number_str:
#         # Check if the character is a digit
#         if char.isdigit():
#             # Convert the character to an integer and add to the list
#             digits.append(int(char))
#     # Return the list of digits
#     return digits

def extract_digits_manually(number):
    digits = []
    number = abs(number)
    if number == 0:
        return [0]

    while number > 0:
        digits.append(number % 10)
        number //= 10

    return digits[::-1]

if __name__ == "__main__":
    num = int(input("Enter a number: "))
    digits = extract_digits(num)
    print(f"Digits in {num}: {digits}")
