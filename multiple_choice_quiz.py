from Quiz import Quiz

questions = [
    "Câu 1: (1,2,3) miêu tả kiểu dữ liệu nào trong Python?\nA. string\nB. Tuple\nC: "
    "object",
    "Câu 2: 5+5 = ?\nA. 10\nB. 15",
]

quizzes = [
    Quiz(questions[0], "B"),
    Quiz(questions[1], "A"),
]


def run_quizzes(quizzes):
    score = 0
    for quiz in quizzes:
        print(quiz.question)
        answer = input("Your answer: ")
        if quiz.answer == answer:
            score += 1
    print(f"Your score is {score}/{len(quizzes)}")


run_quizzes(quizzes)
