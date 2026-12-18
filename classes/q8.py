class ReportCard:

    def __init__(self,name):
        self.name = name
        self.marks = dict({})

    def add_subject(self, subject, marks):
        self.marks[subject] = marks

    def average(self):        
        total_marks = self.marks.values()
        return sum(total_marks)/len(total_marks)

    def highest(self):
        total_marks = self.marks.values()        
        return  max(total_marks)

    def grade(self):        
        if self.average() > 90:
            return "A"
        elif self.average() > 75:
            return "B"
        elif self.average() > 50:
            return "C"        
        else: 
            self.average()
            return "Fail"
    
    def print_report(self):
        print(f"Name: {self.name}")
        print(f"Marks: {self.marks}")
        print(f"Average: {self.average()}")
        print(f"Grade: {self.grade()}")
        print(f"Highest: {self.highest()}")


student_report_card = ReportCard("Ramesh")

student_report_card.add_subject("Maths",90)
student_report_card.add_subject("English",80)
student_report_card.add_subject("Science",70)
print(student_report_card.average())
print(student_report_card.highest())
student_report_card.print_report()






