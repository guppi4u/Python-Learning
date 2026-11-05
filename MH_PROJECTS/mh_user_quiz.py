
"""
Write a program to create a quiz where the player answers multiple-choice
questions. The program should evaluate the player's answers and provide a score
at the end.

"""

quiz_questions = [
    {
        "question": "What is the capital of France?",
        "options": ["London", "Paris", "Berlin", "Madrid"],
        "correct": 1
    },
    {
        "question": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "correct": 1
    },
    {
        "question": "Which planet is closest to the Sun?",
        "options": ["Venus", "Mercury", "Earth", "Mars"],
        "correct": 1
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["Atlantic Ocean", "Indian Ocean", "Pacific Ocean", "Arctic Ocean"],
        "correct": 2
    },
    {
        "question": "Who wrote 'Romeo and Juliet'?",
        "options": ["Christopher Marlowe", "William Shakespeare", "Ben Jonson", "John Webster"],
        "correct": 1
    },
    {
        "question": "What is 10 * 5?",
        "options": ["45", "50", "55", "60"],
        "correct": 1
    },
    {
        "question": "What is the chemical symbol for Gold?",
        "options": ["Go", "Gd", "Au", "Ag"],
        "correct": 2
    },
    {
        "question": "In what year did the Titanic sink?",
        "options": ["1912", "1920", "1905", "1915"],
        "correct": 0
    },
]


# this will display questions looping through dic

def display_question(question_dict, question_number):
    print(f"Question {question_number}: {question_dict['question']}")

    # Loop through THIS question's options
    for index, option in enumerate(question_dict['options']):
        letter = chr(65 + index)  # Convert index to A, B, C, D
        print(f"{letter}) {option}")

    # What should this function print to the screen?

# this will display answers 

def get_user_answer():
    while True:
        user_input = input("Enter your answer (A/B/C/D): ")

        if user_input.upper() in ['A', 'B', 'C', 'D']:  # Check if valid
            converted_index = ord(user_input.upper()) - 65
            return converted_index
        else:
            print("Invalid input! Please enter A, B, C, or D.")

# this will check user answers and compare with correct option 

def check_answer(user_index, correct_index, score):
    # Step 1: Compare
    if user_index == correct_index:
        # Step 2: Correct
        print("Correct")
        score += 1
    else:
        # Step 3: Wrong
        print(f"Wrong! The correct answer was...{chr(correct_index + 65)}")

    # Step 4: Return
    return score


# Main function

def main():
    print('===== WELCOME TO WORLD OF QUIZ =====\n')
    score = 0
    question_number = 1

    for question in quiz_questions:
        # Call functions here
        display_question(question, question_number)
        question_number += 1
        # Get user's answer
        user_answer = get_user_answer()
        # Check the answer and update score
        score = check_answer(user_answer, question["correct"], score)
        # Increment question number
        question_number += 1

    # Print final score here
    print(f"Your final score: {score}/{len(quiz_questions)}")


main()
