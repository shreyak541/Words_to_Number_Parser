# Words to Number Parser

This Python script converts a **number written in English words into its numeric value**.

---

## What Is a Words to Number Parser?

A words to number parser translates **English textual numbers** into actual numeric values.  
It handles integers, decimals, large numbers (thousand, lakh, million, billion), and negatives.

---

## How It Works

1. Prompts you to enter a number in words.  
2. Converts the text to lowercase and splits it into words.  
3. Detects negative numbers (words like "minus" or "negative").  
4. Splits integer and fractional parts if "point" exists.  
5. Converts each word to its numeric equivalent using dictionaries:  
   - `UNITS` for 0–19  
   - `TENS` for 20, 30, … 90  
   - `SCALES` for hundred, thousand, lakh, million, billion, crore  
6. Combines the converted parts into a numeric value.  
7. Prints the final numeric value.  
8. Raises an error if any unknown word is detected.

---

## How to Run

Save the file as `words_to_number_parser.py` and run it:

```bash
python words_to_number_parser.py
