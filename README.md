# Reggy++: A Regex-Based Chatbot

## Project Description
Reggy++ is a simple, interactive chatbot designed to demonstrate the power of regular expressions (regex) in natural language processing. It engages the user in a conversation to extract personal information such as name and date of birth, calculates age, and detects the user's mood to provide appropriate responses involved with positive or motivational quotes.

This project was created as part of assignment `M25MAC005_Assignment1`.

## Features
- **Name Extraction**: Identifies and extracts the user's first name and surname from various input formats.
- **Date Parsing & Age Calculation**: Supports multiple date formats (e.g., `dd-mm-yyyy`, `mm/dd/yy`, `5 May 2002`, `May 5, 2002`) and calculates the user's current age.
- **Mood Detection**: Analyzes user input to detect positive or negative moods, handling common typing errors and elongated words (e.g., "happpy", "saddd").
- **Dynamic Responses**: Provides positive quotes for happy moods and motivational quotes for negative moods.

## File Structure
- `M25MAC005_prob1.py`: The main Python script containing the chatbot logic.
- `M25MAC005_prob1.txt`: A text file containing a reflection on the chatbot's design, strengths, and limitations.
- `M25MAC005_prob1.log`: A log file captured from a sample execution of the chatbot.

## Usage
To run the chatbot, execute the Python script from your terminal:

```bash
python M25MAC005_prob1.py
```

## Example Interaction
```text
Reggy++: Hello! Let's get to know you.
Reggy++: Please enter your full name:
You: My name is Rahul Sharma
Reggy++: Nice to meet you, Rahul.
Reggy++: I detected your surname as Sharma.

Reggy++: Enter your date of birth:
You: 15-08-1995
Reggy++: You are 28 years old.

Reggy++: How are you feeling today?
You: I am feeeling greaaat!
Reggy++: That's great to hear!
Reggy++: Keep smiling! Your positive energy is wonderful.
```

## Dependencies
- Python 3.x
- `re` (Standard Python library)
- `datetime` (Standard Python library)

## Limitations
As noted in `M25MAC005_prob1.txt`, while efficient for specific patterns, the chatbot may struggle with unforeseen formats or complex sentences outside its rule-based logic. It does not maintain context across a long conversation.
