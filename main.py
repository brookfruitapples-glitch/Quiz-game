from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = [] # Create an empty list to store question and answer

for question in question_data:
    question_text = question["text"]
    question_answer = question["answer"]
    new_question = Question(q_text = question_text, q_answer= question_answer)
    question_bank.append(new_question)

quiz = QuizBrain(question_bank)
while quiz.still_has_question():
    quiz.next_question()
print("You've completed the quiz")
print(f"You're final score is: {quiz.correct}/{quiz.question_number}")


