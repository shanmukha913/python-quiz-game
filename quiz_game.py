# Simple Quiz Game in Python
# Console based application

def quiz_game():
    questions = [
        {
            "question": "What is the capital of India?",
            "options": ["A. Delhi", "B. Mumbai", "C. Chennai", "D. Kolkata"],
            "answer": "A"
        },
        {
            "question": "Which keyword is used to create a function in Python?",
            "options": ["A. function", "B. def", "C. define", "D. fun"],
            "answer": "B"
        },
        {
            "question": "Which data type cannot be changed in Python?",
            "options": ["A. List", "B. Set", "C. Dictionary", "D. Tuple"],
            "answer": "D"
        },
        {
            "question": "Which symbol is used for comments in Python?",
            "options": ["A. //", "B. #", "C. <!-- -->", "D. /* */"],
            "answer": "B"
        },
        {
            "question": "Which function is used to take input from the user?",
            "options": ["A. scan()", "B. read()", "C. input()", "D. get()"],
            "answer": "C"
        }
    ]

    score = 0

    print("\n----- Welcome to the Quiz Game -----")

    for q in questions:
        print("\n" + q["question"])
        for option in q["options"]:
            print(option)

        user_choice = input("Enter your answer (A/B/C/D): ").strip().upper()

        if user_choice == q["answer"]:
            print("Correct answer!")
            score += 1
        else:
            print("Wrong answer!")

    print("\n----- Quiz Completed -----")
    print("Your Score:", score, "/", len(questions))

    if score == len(questions):
        print("Excellent performance!")
    elif score >= 3:
        print("Good job, keep learning.")
    else:
        print("Practice more to improve.")


# program starts here
quiz_game()
