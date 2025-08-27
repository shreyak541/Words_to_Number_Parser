UNITS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4,
    "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
    "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13,
    "fourteen": 14, "fifteen": 15, "sixteen": 16,
    "seventeen": 17, "eighteen": 18, "nineteen": 19
}

TENS = {
    "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
    "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90
}

SCALES = {
    "hundred": 100,
    "thousand": 1000,
    "million": 1_000_000,
    "billion": 1_000_000_000,
    "lakh": 100_000,
    "lac": 100_000,
    "crore": 10_000_000
}


def words_to_number(text: str) -> float:
    # Clean the text
    text = text.lower()
    text = text.replace("-", " ")
    text = text.replace(",", " ")
    words = text.split()

    # Handle negative numbers
    sign = 1
    if words and words[0] in ("minus", "negative"):
        sign = -1
        words = words[1:]  # remove the sign word

    # Split into integer & decimal parts 
    if "point" in words:
        point_index = words.index("point")
        int_words = words[:point_index]
        frac_words = words[point_index + 1:]
    else:
        int_words = words
        frac_words = []

    # Convert integer words
    total = 0
    current = 0

    for word in int_words:
        if word == "and":
            continue  # ignore "and"
        elif word in UNITS:
            current += UNITS[word]
        elif word in TENS:
            current += TENS[word]
        elif word == "hundred":
            if current == 0:
                current = 1
            current *= 100
        elif word in SCALES:
            # multiply current and add to total
            if current == 0:
                current = 1
            current *= SCALES[word]
            total += current
            current = 0
        else:
            raise ValueError(f"Unknown word: {word}")

    total += current

    # Convert fraction words (after 'point')
    if frac_words:
        frac_digits = ""
        for word in frac_words:
            if word in UNITS:
                frac_digits += str(UNITS[word])
            else:
                raise ValueError(f"Invalid fractional word: {word}")
        result = float(f"{total}.{frac_digits}")
    else:
        result = float(total)

    # Apply sign and return
    return sign * result

print("                   Words to Number Parser                   ")
print("------------------------------------------------------------")

user_text = input("\nEnter a number in words: ")
try:
    number = words_to_number(user_text)
    print("Numeric value:", number)
except ValueError as e:
    print("Error:", e)