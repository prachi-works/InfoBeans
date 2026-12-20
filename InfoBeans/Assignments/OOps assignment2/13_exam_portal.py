class Exam:
    total_exams = 0

    def __init__(self, exam_name, total_marks, passing_marks):
        if total_marks <= 0 or not 0 <= passing_marks <= total_marks:
            raise ValueError("Invalid exam marks")
        self.exam_name = exam_name
        self.total_marks = total_marks
        self.passing_marks = passing_marks
        Exam.total_exams += 1

    def check_result(self, obtained_marks):
        if not 0 <= obtained_marks <= self.total_marks:
            raise ValueError("Obtained marks are invalid")
        if obtained_marks < self.passing_marks:
            return "Fail"
        percentage = obtained_marks / self.total_marks * 100
        if percentage >= 90:
            return "Pass - A Grade"
        elif percentage >= 75:
            return "Pass - B Grade"
        elif percentage >= 50:
            return "Pass - C Grade"
        return "Pass"


if __name__ == "__main__":
    exam = Exam("Python", 100, 35)
    print(exam.exam_name, exam.check_result(82))
    print("Exams conducted:", Exam.total_exams)
