class QuizBrain: #In PascalCase Style
    def __init__(self, q_list):
        self.question_number = 0
        self.question_list = q_list
        self.total = 0
        self.correct = 0

    def still_has_question(self):
        return self.question_number < len(self.question_list)
    
    def next_question(self):
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        self.total += 1
        user_answer = input(f"Q. {self.question_number}: {current_question.text} (True/False)")
        # Output: Q. 1: A slug's blood is green. (True/False): False
        self.check_answer(user_answer, current_question.answer)

    def check_answer(self, user_answer, correct_answer):
        # Control flow / condition (if else)
        if user_answer == correct_answer:
            self.correct += 1
            print("You got it!")

        else:
            print("That's wrong.")
        print(f"The correct answer was: {correct_answer}")
        print(f"The current score is: {self.correct}/{self.total}\n")