# Integer to Character Converter

A simple Python utility to convert integers (Unicode code points) into their corresponding characters.

## Features
- **Unicode Conversion**: Converts any valid Unicode code point to its character (e.g., 65 -> 'A').
- **Interactive Mode**: Allows real-time conversion of user-provided integers.
- **Robust Handling**:
  - Automatically cleans whitespace from inputs.
  - Gracefully handles non-integer inputs.
  - Detects and informs users about **Surrogate Range** characters (U+D800 to U+DFFF) that cannot be printed in most terminals.

## Prerequisites
- Python 3.6 or higher.

## How to Run
1. Navigate to the project directory.
2. Run the script using Python:
   ```bash
   python int_to_char.py
   ```

## Usage
- Upon running, the script displays several static examples.
- It then enters **Interactive Mode**.
- Enter any integer and press `Enter` to see the conversion.
- Enter `q` to quit the program.

## Technical Note: The Surrogate Range
If you enter a number between **55296** and **57343** (e.g., `55555`), you will see a message stating the character cannot be printed. 

This is because these numbers are reserved for UTF-16 "surrogates" and are not valid standalone characters in the UTF-8 encoding used by most modern terminals (VS Code, PowerShell, etc.). The program is designed to handle this without crashing.

## Examples to Try
- `65`: 'A'
- `8364`: '€' (Euro Symbol)
- `128512`: '😀' (Grinning Face Emoji)
- `122432`: '𒀀' (Cuneiform)
