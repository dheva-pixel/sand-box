def number_to_words(num):
    if not isinstance(num, int):
        raise TypeError("Input must be an integer.")

    if num == 0:
        return "zero"

    if num < 0:
        return "negative " + number_to_words(abs(num))

    ones = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    teens = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
    tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    thousands = ["", "thousand", "million", "billion", "trillion"]

    def _convert_less_than_thousand(n):
        if n == 0:
            return ""
        if n < 10:
            return ones[n]
        if n < 20:
            return teens[n - 10]
        if n < 100:
            return tens[n // 10] + (" " + ones[n % 10] if n % 10 != 0 else "")
        
        result = ones[n // 100] + " hundred"
        remainder = n % 100
        if remainder != 0:
            result += " " + _convert_less_than_thousand(remainder)
        return result

    if num == 0:
        return "zero"

    parts = []
    i = 0
    while num > 0:
        if num % 1000 != 0:
            chunk_words = _convert_less_than_thousand(num % 1000)
            parts.append(chunk_words + (" " + thousands[i] if i > 0 else ""))
        num //= 1000
        i += 1

    return " ".join(filter(None, reversed(parts))).strip()

if __name__ == '__main__':
    try:
        input_number = int(input("Enter a number: "))
        words = number_to_words(input_number)
        print(f"Input: {input_number}")
        print(f"Output: {words}")

    except ValueError:
        print("Invalid input. Please enter an integer.")