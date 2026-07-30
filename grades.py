def calculate_grade(marks):
 if marks >= 90:
    return "A"
 elif marks >= 75:
     return "B"
 elif marks >= 60:
     return "C"
 else:
    return "F"
 def average(marks_list):
    return sum(marks_list) / len(marks_list)
if __name__ == "__main__":
 print("Enter 5 marks:/n")
 marks=list();
 for i in range(0,5):
    marks[i]==int(input())
 print("Marks:", marks)
 print("Average :",average(marks))
 print("Grade:", calculate_grade(marks))