class Test:
    def __init__(self, subject_name, correct_answers, passing_mark):
        self.subject_name = subject_name
        self.correct_answers = correct_answers
        self.passing_mark = int(passing_mark.strip('%'))  # Convert '75%' → 75


class Student:
    def __init__(self, name):
        self.name = name

    def take_test(self, test, student_answers):
        total_questions = len(test.correct_answers)
        correct = 0

        # Compare student answers to correct answers
        for student_ans, correct_ans in zip(student_answers, test.correct_answers):
            if student_ans == correct_ans:
                correct += 1

        # Calculate percentage
        score_percentage = (correct / total_questions) * 100

        # Check pass/fail
        if score_percentage >= test.passing_mark:
            print(f"{self.name} passed the {test.subject_name} test with the score {score_percentage:.1f}%")
        else:
            print(f"{self.name} failed the {test.subject_name} test!")

paper1 = Test('Maths', ['1A', '2C', '3D', '4A', '5A'], '60%')
paper2 = Test('Chemistry', ['1C', '2C', '3D', '4A'], '75%')
paper3 = Test('Computing', ['1D', '2C', '3C', '4B', '5D', '6C', '7A'], '75%')
stu1 = Student('Tom')
stu1.take_test(paper2, ['1C', '2C', '3D', '4A'])
stu2 = Student('John')
stu2.take_test(paper1, ['1B', '2C', '3A', '4A', '5B'])
