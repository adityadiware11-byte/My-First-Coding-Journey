# Python Quiz Application
# Created by Aditya Diware

print("==============================")
print("       PYTHON QUIZ APP")
print("==============================")

questions = [
    {
        "question": "1. Which language is Python?",
        "options": ["A. Programming", "B. Markup",
                    "C. Styling", "D. Database"],
        "answer": "A"
    },
    {
        "question": "2. Which symbol is used for comments?",
        "options": ["A. //", "B. #", "C. @", "D. $"],
        "answer": "B"
    },
    {
        "question": "3. Which function displays output?",
        "options": ["A. input()", "B. print()",
                    "C. show()", "D. display()"],
        "answer": "B"
    },
    {
        "question": "4. Which data type stores True or False?",
        "options": ["A. String", "B. Integer",
                    "C. Boolean", "D. Float"],
        "answer": "C"
    },
    {
        "question": "5. Which keyword creates a function?",
        "options": ["A. function", "B. def",
                    "C. create", "D. fun"],
        "answer": "B"
    }
]

score = 0

print("\nWelcome to the Python Quiz!")
print("Choose the correct answer: A, B, C or D.\n")

for item in questions:

    print(item["question"])

    for option in item["options"]:
        print(option)

    while True:
        answer = input("Your answer: ").upper()

        if answer in ["A", "B", "C", "D"]:
            break

        print("Invalid option. Enter A, B, C or D.")

    if answer == item["answer"]:
        print("Correct answer! ✓\n")
        score += 1
    else:
        print("Incorrect answer!")
        print("Correct answer:", item["answer"], "\n")

print("==============================")
print("         QUIZ RESULTS")
print("==============================")

print("Total Questions:", len(questions))
print("Correct Answers:", score)
print("Wrong Answers:", len(questions) - score)

percentage = (score / len(questions)) * 100

print("Percentage:", round(percentage, 2), "%")

if percentage >= 80:
    print("Performance: Excellent!")
elif percentage >= 60:
    print("Performance: Good!")
else:
    print("Performance: Keep Practising!")

print("==============================")
print("Thank you for playing!")
