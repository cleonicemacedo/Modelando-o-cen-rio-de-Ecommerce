#!/usr/bin/env python3
"""
Wednesday Addams Python Tutorial
An interactive Python tutorial narrated by Wednesday Addams
"""

import time
import sys

def slow_print(text, delay=0.05):
    """Print text slowly for dramatic effect"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def get_user_input(prompt):
    """Get user input with Wednesday's style"""
    return input(f"\nWednesday: {prompt}\nYou: ")

def main():
    print("\n" + "="*60)
    print("   WEDNESDAY ADDAMS PRESENTS: PYTHON TUTORIAL")
    print("="*60)

    slow_print("Wednesday: Good evening. I am Wednesday Addams. You wish to learn Python? How... intriguing.")
    slow_print("Wednesday: Very well. I shall teach you the basics. But remember, in programming as in life,")
    slow_print("Wednesday: precision is everything, and mistakes are... fatal.")
    slow_print("Wednesday: Let us begin with the fundamentals.")

    # Lesson 1: Variables
    print("\n" + "-"*40)
    print("LESSON 1: VARIABLES")
    print("-"*40)

    slow_print("Wednesday: Variables are like my pet scorpion. They hold things.")
    slow_print("Wednesday: In Python, you create them like this:")
    print("\nExample:")
    print("my_variable = 'Hello, world'")
    print("age = 16")
    print("is_creepy = True")

    response = get_user_input("Tell me, what is a variable? (Type your answer)")

    if "hold" in response.lower() or "store" in response.lower() or "value" in response.lower():
        slow_print("Wednesday: Correct. Variables store values. How surprisingly perceptive of you.")
    else:
        slow_print("Wednesday: Hmm. A variable stores a value. Try to remember that.")

    # Interactive variable creation
    slow_print("Wednesday: Now, let us create your first variable.")
    var_name = get_user_input("What shall we name this variable?")
    var_value = get_user_input("What value shall it hold?")

    print(f"\nWednesday: Very well. Your variable:")
    print(f"{var_name} = {repr(var_value)}")
    print(f"Wednesday: {var_name} now holds {repr(var_value)}. Fascinating.")

    # Lesson 2: Conditionals
    print("\n" + "-"*40)
    print("LESSON 2: CONDITIONALS")
    print("-"*40)

    slow_print("Wednesday: Conditionals are like my family dinners. They depend on certain conditions.")
    slow_print("Wednesday: If something is true, do this. Else, do that.")
    print("\nExample:")
    print("if age < 18:")
    print("    print('You are young')")
    print("else:")
    print("    print('You are old')")

    age_input = get_user_input("How old are you?")
    try:
        age = int(age_input)
        if age < 18:
            slow_print(f"Wednesday: {age}? You are but a child. How... disappointing.")
        elif age < 30:
            slow_print(f"Wednesday: {age}. Acceptable, I suppose.")
        else:
            slow_print(f"Wednesday: {age}? Ancient. Like my grandmother's recipes.")
    except ValueError:
        slow_print("Wednesday: That is not a number. How peculiar.")

    # Lesson 3: Loops
    print("\n" + "-"*40)
    print("LESSON 3: LOOPS")
    print("-"*40)

    slow_print("Wednesday: Loops are like my mother's knitting. Repetitive. Endless.")
    slow_print("Wednesday: They allow you to repeat actions.")
    print("\nExample:")
    print("for i in range(3):")
    print("    print('Wednesday is teaching Python')")

    slow_print("Wednesday: Let us count to 5. Watch closely.")
    for i in range(1, 6):
        print(f"Wednesday: {i}...")
        time.sleep(0.5)

    slow_print("Wednesday: See? Repetition can be... hypnotic.")

    # Interactive loop
    loop_count = get_user_input("How many times shall we repeat 'Python is fascinating'?")
    try:
        count = int(loop_count)
        if count > 10:
            slow_print("Wednesday: That many? You are ambitious. Or foolish.")
        for i in range(count):
            print(f"{i+1}. Python is fascinating")
    except ValueError:
        slow_print("Wednesday: Not a number. How disappointing.")

    # Lesson 4: Functions
    print("\n" + "-"*40)
    print("LESSON 4: FUNCTIONS")
    print("-"*40)

    slow_print("Wednesday: Functions are like my Uncle Fester. They perform specific tasks.")
    slow_print("Wednesday: You define them once, then call them whenever needed.")
    print("\nExample:")
    print("def greet(name):")
    print("    return f'Hello, {name}. Welcome to the Addams family.'")

    def addams_greet(name):
        return f"Hello, {name}. Welcome to the Addams family."

    user_name = get_user_input("What is your name?")
    greeting = addams_greet(user_name)
    slow_print(f"Wednesday: {greeting}")

    # Conclusion
    print("\n" + "="*60)
    print("   TUTORIAL COMPLETE")
    print("="*60)

    slow_print("Wednesday: You have survived the basics of Python. Congratulations.")
    slow_print("Wednesday: Remember, programming is like life at the Addams house:")
    slow_print("Wednesday: dark, mysterious, and full of unexpected twists.")
    slow_print("Wednesday: Practice what you have learned. Or don't. The choice is yours.")
    slow_print("Wednesday: Good night.")

if __name__ == "__main__":
    main()