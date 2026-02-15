# M25MAC005_prob1.py
# Regex-based Interactive Chatbot
# Features:
# 1. Extracts surname from full name
# 2. Accepts multiple birthday formats and calculates age
# 3. Detects mood with tolerance for minor spelling errors
# 4. Provides motivational or positive quotes based on mood

import re
from datetime import date

# NAME PROCESSING

def extract_fullname(text):
    """
    Extract first name and surname from user input.
    Works for:
    - Rahul Sharma
    - My name is Rahul Sharma
    - I am Rahul Kumar Singh
    """
    cleaned = re.sub(r"(my name is|i am|i'm|this is|name is)", "", text, flags=re.I)
    words = re.findall(r"[A-Za-z]+", cleaned)

    if len(words) >= 2:
        return words[0].capitalize(), words[-1].capitalize()
    return None, None


#  MOOD DETECTION 

def detect_user_mood(text):
    """
    Detect mood using regex.
    Handles repeated letters:
    happyyy, saddd, goood, angryyy
    """
    t = text.lower()

    positive_patterns = [
        r"ha+p+y+",
        r"go+o*d+",
        r"gre+a+t+",
        r"fi+n+e+",
        r"aw+e+so+me+",
        r"ok+a*y*"
    ]

    negative_patterns = [
        r"sa+d+",
        r"an+gry+",
        r"ba+d+",
        r"up+se+t+",
        r"tir+ed+",
        r"de+pre+s+s*ed+"
    ]

    for p in positive_patterns:
        if re.search(p, t):
            return "positive"

    for n in negative_patterns:
        if re.search(n, t):
            return "negative"

    return "neutral"


#  QUOTE SECTION 

def get_positive_quote():
    quotes = [
        "Keep smiling! Your positive energy is wonderful.",
        "Happiness grows when you share it. Stay cheerful!",
        "That's great! Positive vibes lead to great things.",
        "Enjoy the moment and keep the good mood going."
    ]
    return quotes[date.today().day % len(quotes)]


def get_motivational_quote():
    quotes = [
        "This is just a phase. Things will improve soon.",
        "Stay strong. Tough times never last forever.",
        "Take a deep breath. You are doing better than you think.",
        "Give yourself time and kindness. Better days are coming."
    ]
    return quotes[date.today().day % len(quotes)]



# DATE UTILITIES 

def fix_year(y):
    """Convert 2-digit year to 4-digit."""
    if y < 100:
        current = date.today().year % 100
        return 2000 + y if y <= current else 1900 + y
    return y


def month_number(name):
    months = {
        "jan":1, "feb":2, "mar":3, "apr":4, "may":5, "jun":6,
        "jul":7, "aug":8, "sep":9, "oct":10, "nov":11, "dec":12
    }
    return months.get(name[:3].lower())


def valid_birthdate(d, m, y):
    try:
        dob = date(y, m, d)
        return dob <= date.today()
    except:
        return False


def calculate_age(d, m, y):
    today = date.today()
    age = today.year - y
    if (today.month, today.day) < (m, d):
        age -= 1
    return age


def parse_dob(text):
    """
    Supported formats:
    dd-mm-yyyy
    mm/dd/yy
    5 May 2002
    May 5, 2002
    """
    t = text.lower()

    # Numeric formats
    num_match = re.search(r"(\d{1,2})[/-](\d{1,2})[/-](\d{2,4})", t)
    if num_match:
        a, b, y = map(int, num_match.groups())
        y = fix_year(y)

        if valid_birthdate(a, b, y):
            return a, b, y
        if valid_birthdate(b, a, y):
            return b, a, y

    # Format: 5 May 2002
    text_match1 = re.search(r"(\d{1,2})\s+([a-z]+)\s+(\d{2,4})", t)
    if text_match1:
        d, m, y = text_match1.groups()
        m = month_number(m)
        y = fix_year(int(y))
        if m and valid_birthdate(int(d), m, y):
            return int(d), m, y

    # Format: May 5, 2002
    text_match2 = re.search(r"([a-z]+)\s+(\d{1,2}),?\s+(\d{2,4})", t)
    if text_match2:
        m, d, y = text_match2.groups()
        m = month_number(m)
        y = fix_year(int(y))
        if m and valid_birthdate(int(d), m, y):
            return int(d), m, y

    return None



#  MAIN CHATBOT 

def start_chat():
    print("Reggy++: Hello! Let's get to know you.")

    # Name 
    while True:
        name_input = input("Reggy++: Please enter your full name:\nYou: ")
        first, last = extract_fullname(name_input)
        if first:
            print(f"Reggy++: Nice to meet you, {first}.")
            print(f"Reggy++: I detected your surname as {last}.")
            break
        print("Reggy++: Please enter both first name and surname.")

    # Birthday 
    while True:
        dob_input = input("Reggy++: Enter your date of birth:\nYou: ")
        dob = parse_dob(dob_input)
        if dob:
            d, m, y = dob
            age = calculate_age(d, m, y)
            print(f"Reggy++: You are {age} years old.")
            break
        print("Reggy++: I couldn't understand the format. Try like 12-05-2002 or 5 May 2002.")

    # Mood 
    mood_text = input("Reggy++: How are you feeling today?\nYou: ")
    mood_state = detect_user_mood(mood_text)

    if mood_state == "positive":
        print("Reggy++: That's great to hear!")
        print("Reggy++:", get_positive_quote())

    elif mood_state == "negative":
        print("Reggy++: I'm sorry to hear that.")
        input("Reggy++: Is everything okay? You can share if you want.\nYou: ")
        print("Reggy++: Thank you for sharing.")
        print("Reggy++:", get_motivational_quote())

    else:
        print("Reggy++: Thanks for sharing your mood.")

    print(f"Reggy++: It was nice talking to you, {first} {last}. Goodbye!")



#  ENTRY POINT 

if __name__ == "__main__":
    start_chat()
