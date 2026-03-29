📦 Build Your Own JSON Parser

A minimal JSON parser built from scratch to understand the fundamentals of lexical analysis and parsing.

This project is part of a step-by-step journey to build a fully functional JSON parser.

🚀 What This Version Supports

This implementation only supports:

✅ Valid JSON:

{}

❌ Everything else is considered invalid.

🧠 How It Works

The parser is built in two stages:

1. Lexer (Tokenization)
Reads input character by character
Ignores whitespace (space, tab, newline)
Converts:
{ → left
} → right
Any other character → invalid

2. Parser (Syntax Checking)
Accepts only this pattern:
[left, right]
Ensures:
Exactly 2 tokens
First is {
Second is }

⚙️ How to Run

1. Clone the repo
git clone https://github.com/your-username/json-parser.git
cd json-parser

2. Run the program
python app.py <input_file>
🧪 Example
✅ valid.json
{}

Run:

python app.py valid.json

Output:

valid json

Exit code:
0
❌ invalid.json
{abc}

Run:

python app.py invalid.json

Output:

Invalid json

Exit code:

1

🔢 Exit Codes
Code	Meaning
0	Valid JSON ✅
1	Invalid JSON ❌

📁 Project Structure
.
├── app.py
└── README.md
🌱 Next Steps

This is just the beginning. Future steps will include:

Parsing key-value pairs
Supporting strings
Adding numbers, booleans, and null
Handling nested objects and arrays
🎯 Goal of This Project

To understand how real parsers work by building one from scratch:

Lexical Analysis
Syntax Parsing
CLI Tool Design

📚 Inspiration
JSON Standard: https://www.json.org/
“Dragon Book” — Compilers: Principles, Techniques, and Tools

🧑‍💻 Author
Built as part of a learning challenge to understand parsing deeply.