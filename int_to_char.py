import sys

def convert_to_unicode_char(n):
    """Converts an integer (Unicode code point) to its corresponding character."""
    try:
        return chr(n)
    except (ValueError, OverflowError) as e:
        return f"Error: {e}"

def convert_digit_to_char(n):
    """Converts a single integer digit to its string character representation."""
    return str(n)

def main():
    print("--- Integer to Character Conversion Examples ---")
    
    # Example 1: Unicode Code Point Conversion
    # 65 is 'A', 97 is 'a', 8364 is '€'
    code_points = [65, 97, 8364, 128512]
    print("\n1. Unicode Code Point Conversion (using chr()):")
    for cp in code_points:
        print(f"Integer {cp} -> Character: '{convert_to_unicode_char(cp)}'")

    # Example 2: Digit to Character Conversion
    # Simple conversion of a digit to its character equivalent.
    digit = 7
    print("\n2. Simple Digit to Char Conversion (using str()):")
    print(f"Integer {digit} -> Character: '{convert_digit_to_char(digit)}'")

    # Example 3: Handling a sequence
    sequence = [72, 101, 108, 108, 111, 33]
    word = "".join(chr(i) for i in sequence)
    print(f"\n3. Sequence Conversion: {sequence} -> '{word}'")

    # Interactive User Input
    print("\n--- Interactive Mode ---")
    print("Enter integers to convert to characters (or 'q' to quit):")
    while True:
        user_input = input("> ").strip()
        if not user_input:
            continue
        if user_input.lower() == 'q':
            break
        try:
            val = int(user_input)
        except ValueError:
            print(f"'{user_input}' is not a valid integer. Please try again.")
            continue

        char = convert_to_unicode_char(val)
        if "Error" in char:
            print(char)
        else:
            try:
                print(f"Result for Integer {val}: '{char}'")
            except UnicodeEncodeError:
                print(f"Result for Integer {val}: [Surrogate character (U+{val:04X}) cannot be printed in this terminal]")

if __name__ == "__main__":
    main()
